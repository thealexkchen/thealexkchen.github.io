# Sparsity

> **Reading path — from restraint to reach.** 1. Regularization and resource conservation → 2. sparse access versus a large latent memory → 3. bridges and topology → 4. adaptive representations under OOD → 5. exploration followed by selection. The numbered headings and blue commentary blocks are an editorial layer around Alex's original writing and archived conversations, not replacements for it.

> 🛠 **Co-authored / mixed** — substantially Alex's own writing with one pasted transcript section. Reclassified upward after reading. [What this label means](https://www.alexkchen.com/3ad633681625813a85def6f96b2b1901).

> **What's in here:** one of the two pages his own LessWrong bio names as a personal fascination. Sparsity treated as a single principle across five levels at once: L1 regularization, RL with sparse rewards, sparse distributed memory (Bricken/Hawkins), Cannistraci's ultra-sparse-advantage brain networks, and *social* sparsity — "knowing when to **not** say hi to everyone you know." The load-bearing claim is a risk asymmetry: at extreme sparsity your positive-to-negative interaction ratio rises sharply and your extreme downside collapses, at the cost of some upside. Plus a two-stroke creativity model (inhale chaos / exhale structure) with actual cadences. Ends where it started: *the Tao is sparse.*

(network science, 2026-06-05): [ChatGPT: Check out this chat](https://chatgpt.com/share/6a22cf3a-f7dc-83ea-8100-a401d8ee26a9)

[ChatGPT: Check out this chat](https://chatgpt.com/share/6a22cfe6-4c04-83ea-8e6d-f19e80c2b229)

[Sparsity encourages serendipity](https://www.alexkchen.com/242633681625806a8bb5cc8915164913)

[claude.ai](https://claude.ai/share/d65407c8-712d-4f7d-861c-1c28b29282fb)

### I. Doing more with less — and what is being conserved?

> **Editorial commentary (new):** Alex's opening proposition, “SPARSITY IS REGULARIZATION,” is the seed of the notebook. The interesting question is not whether fewer things are always better, but whether limiting *simultaneous* interactions prevents interference and frees resources for the interactions that matter. Sparse activation, sparse weights, sparse storage and sparse social contact are four different budgets; selective use can coexist with abundant latent capacity.

> The following personal writing is retained verbatim. Its claim about extreme sparsity and positive-to-negative interactions is a hypothesis about **selection**, not a mathematical consequence of deleting interactions at random.

SPARSITY IS REGULARIZATION.

complexity-robustness tradeoff

SPARSITY IS ONE OF THE MOST INTERESTING “autistic special interests” (given how autism is often the opposite of sparsity).

“doing more with less” (less memory, fewer NN layers, etc…)

When you go to the limit of extreme sparsity, your ratio of positive to negative interactions goes WAY up, *and* you drastically lower your extreme downside risk

[you also lower some extreme upside risk, but extra serendipity means u might be able to capture .5% of value of a unicorn u seeded]

(some generalists are quite sparse!)

sparsity is knowing when to *not* say hi to everyone you know
knowing when *not* to remember everything
knowing how to preserve your valuable compute cycles so you can think as well as you were in your "ideal 12 year old unschooled environment"
knowing that ALL of this is what makes you more able to gain social access when it really matters, and not just with the early-stage

The Tao is sparse… (the tao is silent)…

(distributed computations require sparsity! this form of sparsity can give you better context)

### II. The paradox — a vast latent archive, a sparse working set

> **Editorial commentary:** “knowing when not to remember everything” and preserving compute cycles raise a tension: deleting all unused knowledge may destroy discovery, but retrieving and attending to everything creates interference. The stronger formulation is to retain a large *addressable* space and spend a small activation/retrieval budget. A sparse distributed memory (Kanerva, later Bricken) concerns address and access patterns; sparse reward concerns the frequency of supervisory signals. They need not increase or decrease together.

> [Bricken & Pehlevan: Attention Approximates Sparse Distributed Memory](https://arxiv.org/abs/2111.05498) establishes a specific geometric relationship under data assumptions, not a general theorem that all attention or human memory is sparse. The original question (a private page) develops this distinction.

sparse reinforcement learning

“reinforcement learning with sparse rewards” […suspense…]

[VC has... sparse reward structure…]

Trenton Bricken was into sparse distributed memory (Jeff Hawkins originally)… NOT THE SAME TYPE OF SPARSITY AS “RL WITH SPARSE REWARDS” (or L2-norm-regularization)

maximum-entropy is minimum-sparsity (well.. NOT QUITE). and the “NOT QUITE” is interesting.

===

### III. Keep the weak bridges, not just the strongest connections

> **Editorial commentary:** The network examples make the social claim precise. A globally sparse graph can have dense local communities and a small set of cross-community bridges, and a person can have many contacts but little redundancy among their contacts. Removing weak ties indiscriminately can make a network brittle; selectively reducing redundant ties can save time while preserving access to unfamiliar communities. That is why the shape of the connection pattern matters more than density alone.

> [Burt: Structural Holes and Good Ideas](https://doi.org/10.1086/421787) links brokerage with access to differentiated ideas in studied networks. It does not establish that greater sparsity always increases serendipity. Read (a private page) for effective size, constraint, clustering, overlap and spectral cuts. Cannistraci's ultra-sparse learning work, below, is a separate empirical argument about particular neural-network topologies.

DIFFERENT KIND OF SPARSITY:

[Carlo V. Cannistraci-Tsinghua Laboratory of Brain and Intell…](https://brain.tsinghua.edu.cn/en/info/1010/1003.htm)

*In the Center for Complex Network Intelligence (CCNI), we are interested to investigate three key brain network features adopted for efficient computing: connectivity sparsity, connectivity morphology and neuro-glia coupling.*

*On sparsity, see our study “Epitopological learning and Cannistraci-Hebb network shape intelligence brain-inspired theory for ultra-sparse advantage in deep learning” is published in The Twelfth International Conference on Learning Representations (ICLR) 2024. On sparse morphology, see our study “Neuromorphic dendritic network computation with silent synapses for visual motion perception”2 is published in Nature Electronics.*

===

### IV. The adaptive question — does the representation change when the task is unfamiliar?

> **Editorial commentary:** The preceding [Cannistraci–Hebb ICLR 2024 paper](https://proceedings.iclr.cc/paper_files/paper/2024/hash/c9ef471a579197c4ed99df2aa542ce97-Abstract-Conference.html) tests designed sparse connectivity. The next paper tests *activation/representation sparsity* under distribution shift. These are different mechanisms: a dense network can concentrate activation into a few directions, and an architecturally sparse network can have distributed activation.

> [Jin et al., Farther the Shift, Sparser the Representation](https://arxiv.org/abs/2603.03415) reports stronger hidden-state sparsity on studied harder/OOD inputs and uses it for curriculum-based in-context learning. Its observed association does not license pruning arbitrary activations. A consequential test would match difficulty, inference cost and representation basis, perturb selected versus random directions, and evaluate held-out task accuracy and calibration. This is related to the earlier OOD epistasis proposal: compare factorized and unfactorized models by whether they preserve previously unseen interaction reversals, not whether a representation happens to look sparse.

## Farther the Shift, Sparser the Representation: Analyzing OOD Mechanisms in LLMs

[Mingyu Jin](https://arxiv.org/search/cs?searchtype=author&query=Jin,+M), [Yutong Yin](https://arxiv.org/search/cs?searchtype=author&query=Yin,+Y), [Jingcheng Niu](https://arxiv.org/search/cs?searchtype=author&query=Niu,+J), [Qingcheng Zeng](https://arxiv.org/search/cs?searchtype=author&query=Zeng,+Q), [Wujiang Xu](https://arxiv.org/search/cs?searchtype=author&query=Xu,+W), [Mengnan Du](https://arxiv.org/search/cs?searchtype=author&query=Du,+M), [Wei Cheng](https://arxiv.org/search/cs?searchtype=author&query=Cheng,+W), [Zhaoran Wang](https://arxiv.org/search/cs?searchtype=author&query=Wang,+Z), [Tianlong Chen](https://arxiv.org/search/cs?searchtype=author&query=Chen,+T), [Dimitris N. Metaxas](https://arxiv.org/search/cs?searchtype=author&query=Metaxas,+D+N)

> In this work, we investigate how Large Language Models (LLMs) adapt their internal representations when encountering inputs of increasing difficulty, quantified as the degree of out-of-distribution (OOD) shift. We reveal a consistent and quantifiable phenomenon: as task difficulty increases, whether through harder reasoning questions, longer contexts, or adding answer choices, the last hidden states of LLMs become substantially sparser. In short, \textbf{\textit{the farther the shift, the sparser the representations}}. This sparsity--difficulty relation is observable across diverse models and domains, suggesting that language models respond to unfamiliar or complex inputs by concentrating computation into specialized subspaces in the last hidden state. Through a series of controlled analyses with a learning dynamic explanation, we demonstrate that this sparsity is not incidental but an adaptive mechanism for stabilizing reasoning under OOD. Leveraging this insight, we design \textit{Sparsity-Guided Curriculum In-Context Learning (SG-ICL)}, a strategy that explicitly uses representation sparsity to schedule few-shot demonstrations, leading to considerable performance enhancements. Our study provides new mechanistic insights into how LLMs internalize OOD challenges. The source code is available at the URL:

> [this https URL](https://github.com/MingyuJ666/sparsityLLM)

====

### V. Alternate exploration and compression — without collapsing the archive

> **Editorial commentary:** The last dialogue proposes deliberate alternation: explore a broad possibility space, then retain and act on a narrow set of combinations. Unlike permanent pruning, the schedule can reopen possibilities. The research version is to compare constant sparse selection, constant broad exploration and alternating budgets under equal time/compute. Score useful new combinations that survive testing, not sheer novelty or output length. This fits the [〰️Selective Resonance: A History of Sparsity, Harmonics, Koopman & Pseudospectra](https://www.alexkchen.com/3f863368162581feafa7d06e7d0f96b5) and the (a private page) without asserting a single neural or personality parameter for sparsity.

> The following creativity discussion is earlier model-generated material. Its claims about DMN, locus coeruleus, criticality and neurotypes are hypotheses/analogies, not diagnostic evidence.

Short answer: alternating is not “the key,” but it’s a very sharp key on the ring. Creativity tends to run on a two-stroke engine: inhale chaos, exhale structure.

### What “sparsity” maps to in the brain

- **Low sparsity (broad, messy):** lots of nodes active, weak gating, wide associative spread. Think divergent thinking, DMN up, tonic locus coeruleus, low “neural gain,” lower precision in predictive processing terms.
- **High sparsity (tight, selective):** few nodes active, strong top-down control. Convergent thinking, executive network up, phasic LC, higher neural gain, high precision weighting.

Great creatives aren’t stuck in one. They **switch**. Flexibly.

### Why alternation works

- **Search vs prune:** low sparsity explores the space; high sparsity compresses, prunes, and crafts.
- **Escaping ruts:** broadening temporarily flattens your attractor landscape so you can hop basins; focusing then deepens the new one.
- **Precision scheduling (predictive processing):** lower precision lets new hypotheses enter; higher precision locks in the good ones.
- **Criticality:** you hover near the edge of chaos. Too dense = noise soup; too sparse = sterile minimalism. Cycling keeps you metastable.

### How to do it on purpose (fast, practical)

Pick a cadence and actually enforce it. A few good ones:

- **30–7–3 loop (x3):**

  30 min low-sparsity generate → 7 min walk/defocus → 3 min triage to pick keepers.

  After three loops, do a 25 min high-sparsity edit.

- **90-min ultradian:**

  First 45 min messy (sketch, brainstorm, weird inputs), next 45 min surgical (outline, code, compose, edit).

State shifters that work embarrassingly well:

- **To go low-sparsity:** defocused gaze, outdoor walk, novel inputs, freewriting with a stupidly low bar, pink/brown noise, slightly cooler room, wider FOV.
- **To go high-sparsity:** timebox + hard constraint, single small screen, windowless tab set, earplugs, warmer light, standing desk, checklist for “what exactly am I producing.”

### “Am I too far in one state?”

- Stuck broad: 100 tabs, 0 commits. Pull yourself into high sparsity with a 15-min “only outline” sprint and a rule: must delete 50% of ideas.
- Stuck narrow: polishing sentence 2 for an hour. Force a 10-minute idea burst: generate 10 alternative framings, no editing allowed.

### ADHD-flavored footnote (since you keep asking about sparsity)

ADHD often means **low input sparsity** by default. Translation: you’ll naturally excel at the messy-expansive phase and need deliberate friction for the pruning phase. Stronger constraints, shorter editing sprints, and visible “finish lines” help you not drown in your own novelty.

“the tao of code”

the unseen is often present in the sparse (needle in a haystack

- [sparsity and serendipity](https://www.alexkchen.com/242633681625806a8bb5cc8915164913)
