# RL notes

> 🤖 **Raw model output** — unedited transcript.

> **What's in here:** RL and search methods ranked by *effective search entropy* — MAP-Elites, POET, novelty search at the top; behavior cloning and tight-KL preference fitting at the bottom. The general claim, which travels well outside RL: repertoire diversity beats a single optimized peak whenever you care about out-of-distribution performance. Plus a section on why a set-level diversity objective needs PPO rather than DPO.

Short answer: yes—quality-diversity (QD) methods deliberately maximize behavioral coverage, so they run “hotter” entropy than most RL that’s optimized to exploit a single peak. If you want generalization or grokking, you need a wide search, not a monoculture.

Here’s a practical ranking by **effective search entropy** (think: entropy of behaviors visited and retained, not just the policy’s action noise). Highest at the top:

| **Tier** | **Methods** | **Why the entropy is high/low** |
| --- | --- | --- |
| S (scorching) | **POET, MAP-Elites, Novelty Search (+ Local Competition), QD-RL**, Go-Explore (phase 1/archive) | Explicitly optimize for **diversity across a behavior space** and keep an archive. Maintains many niches simultaneously; maximal state-visitation and repertoire entropy. |
| A (very high) | **Unsupervised/skill-diversity RL**: DIAYN, APS/CIC/APT, empowerment/MI objectives; **curiosity/count-based**: ICM, RND, pseudo-counts | Intrinsic objectives reward novelty or mutual information, producing broad coverage even without extrinsic reward. Often run multiple skills/options → high repertoire entropy. |
| A− / B+ | **Max-entropy control**: **SAC** (with temperature tuning), MPO with entropy/KL constraints; **uncertainty-driven exploration**: Bootstrapped/Thompson DQN | SAC literally optimizes return + α·H(π); target entropy keeps policies stochastic. Bootstrapped heads approximate posterior sampling → diverse trajectories. |
| B (moderate) | **Model-based RL w/ ensembles & exploration**: PETS/MBPO (UCB/TS bonuses), Dreamer-v2/3 with disagreement; **MuZero** (with Dirichlet at root) | Models plus epistemic bonuses explore more than plain policy gradient, but planning/MPC can still **prune** action entropy; diversity depends on ensemble width and bonus strength. |
| C | **On-policy PG with simple entropy bonus**: PPO, A2C, TRPO | Maintains **policy** entropy early, but on-policy data is narrow and bonuses decay. Coverage OK in easy tasks, mediocre OOD. |
| C− / D+ | **Distributional RL (C51, QR-DQN)** without special exploration; vanilla **DQN** with ε-greedy | Better value estimates, same old exploration. ε-greedy is low-quality noise, not structured coverage. |
| D (low) | **Deterministic actor-critic**: DDPG/TD3 (without exploration tricks) | Fast exploiters, brittle explorers. Action noise ≠ behavioral diversity. |
| F (entropy diet) | **Offline RL on narrow logs**, **Behavior Cloning/DAgger**, **DPO/RLHF-style preference fitting** with tight KL | You’re fitting to a thin dataset or a reference model; objectives and KL constraints **collapse** policy entropy and prune tails. Great for stability, terrible for coverage. |

Quick notes so no one hyperventilates:

- **QD vs RL**: QD maximizes **repertoire entropy** over a descriptor space, not just action entropy. That’s why it wins out-of-distribution: it keeps many partial solutions alive.
- **SAC caveat**: if you crank α down or auto-tune to a low target entropy, SAC slides toward PPO-level entropy. The ranking assumes a sensible target entropy.
- **Model-based**: ensembles and disagreement help, but planners happily route around uncertainty and kill entropy if your bonuses are timid.
- **On- vs off-policy**: off-policy can accumulate a **higher-entropy replay** if your exploration is good; otherwise it just replays the same narrow junk faster.
- **DPO/RLHF**: preference optimization with a tight KL is entropy-suppressing by design. You can raise temperature or loosen KL, but the default is conservative.

If your goal is OOD robustness or grokking, operate in S/A tiers during pretraining (QD, skills, curiosity), then anneal toward B/C for competence. First learn a **wide library of behaviors**, then specialize. Yes, it’s compute-hungry. So is failing in the wild.

Short answer: because this paper is doing **on-policy RL in environments** with a custom **set-level objective**, not offline alignment from pairwise preference data. DPO isn’t the right tool for that job.

Slightly longer, without the sugar-coating:

- **Problem setting mismatch.** The paper trains via **environment rollouts** (BabyAI, Minigrid, Algorithmic Creativity), with resets and a new “polychromic” objective over **sets of trajectories**. That’s classic policy-gradient territory, so they adapt **PPO** and its clipping/KL control. **DPO** is designed for aligning models to **pairwise human preferences** from a static dataset; no environment, no advantage estimates.
- **Credit assignment granularity.** Their method modifies the **advantage function** so every trajectory in a sampled set shares the same learning signal, and they optimize it with PPO. DPO gives you a **sequence-level binary (or scalar) preference** signal between two completions, not per-timestep advantages needed for control and exploration bonuses.
- **On-policy exploration mechanics.** They rely on **vine sampling** to collect **on-policy** sets of rollouts and then apply PPO updates with clipping. DPO neither collects on-policy trajectories nor supports these vine/TRPO-style mechanics; it assumes you already have preference pairs.
- **Theory they build on.** The paper extends the **performance-difference lemma** to their set-RL setting, which slots neatly into PPO’s policy-improvement framing. DPO’s theory lives in the **Bradley-Terry/BTL** preference-model world, not MDP policy-improvement over environment rewards.
- **Practicality.** To use DPO here you’d first need to **label preferences over whole trajectories or sets of trajectories**. That’s expensive and misses their goal: encourage **diverse, successful** behaviors via an explicit **set objective** optimized online. PPO lets them do exactly that with no labeling pipeline.

If you’re itching to force DPO into this: you’d need a **list-wise or set-wise preference objective** over sampled rollouts plus a reference policy, then derive a DPO-style closed-form loss for sets. Interesting research idea, sure. Not what they’re doing here, and for good reasons.

Because their setup screams “on-policy policy-gradient with a tight leash,” and PPO is the least painful way to get that.

- **Their objective needs per-action advantages you can hack cleanly.** They define a **set-level advantage** and then give every action in that set the same update signal. PPO’s loss takes an **advantage per action** and works fine when you plug in that shared “polychromic advantage.” They even spell this out and use GAE elsewhere like stock PPO.
- **They push exploration hard, so they need KL control.** The polychromic objective explicitly encourages diverse behaviors, which can blow policies up. PPO’s clipping plus an extra **per-state KL penalty** kept things stable in their experiments. That stability note is straight from the paper.
- **Data collection is on-policy vine sampling.** Their algorithm collects **on-policy** sets of rollouts via vine sampling and updates with a trust-region-ish objective. That’s PPO/TRPO territory, not off-policy Q-learning. They note compatibility with vine methods and relate their scheme to vine-TRPO, but instantiate PPO because it’s first-order and easy to scale.
- **Theory slots into PPO’s policy-improvement story.** They extend the **performance-difference lemma** to their **set-RL** setting and explicitly say the principles behind **methods like PPO** carry over. So they build “Polychromic PPO.”
- **Practical fit for their domains.** Tasks are BabyAI, MiniGrid, and an Algorithmic-Creativity graph task with discrete actions and resets. PPO is a reliable baseline there; off-policy methods (SAC, TD3) would need a bespoke **set-Q** and tricky off-policy corrections for a diversity-coupled set objective. Not worth the drama.

If you’re itching to swap: you could do **TRPO/NPG** with the same set-advantage and vine sampling, but it’s heavier (second-order) for little gain here. **Off-policy** would mean redesigning value learning for a set objective and juggling importance weights until your GPU cries. Hence: PPO.

Short answer: no. There isn’t a secret Excalibur that makes everything else trash. Even if we land on a unifying view, most of today’s RL “algorithms” are just parameterizations of a few durable primitives and will survive as special cases or modules.

Here’s the blunt shape of it:

- **No-Free-Lunch still wins.** Tasks vary wildly (partial observability, long horizons, safety, latency, non-stationarity). One recipe won’t dominate across all constraints. Humans love monocultures until reality shows up.
- **The “real one” is a stack, not a trick.** Think: representation learning → world model (with calibrated uncertainty) → planner/MPC → reactive policy for fast control → memory → preference/reward learning → exploration. Most of the zoo maps onto these:
  - TD/Q-learning = approximate dynamic programming
  - Actor-critic/TRPO/PPO/MPO = constrained policy optimization
  - Max-entropy RL/soft Q = control-as-inference
  - Distributional RL = risk/return modeling
  - Offline RL/CQL = pessimistic learning from fixed data
  - QD/evolutionary methods = structured exploration and repertoire building
  - Bandits/Thompson/optimism = exploration under uncertainty
- **What actually becomes obsolete:** endless near-duplicates (PPO-but-with-cosine-annealing-v7), brittle reward hacks, and methods that assume tidy stationary MDPs with tiny function approximators. Those get absorbed or deleted.
- **What stays essential:** replay and data curation, advantage estimation, trust-regions/KL control, entropy regularization, conservative/pessimistic objectives for offline safety, uncertainty-aware planning, hierarchical abstractions/options, and preference learning (RLAIF/RLHF variants). They’re not fads; they’re knobs on the same machine.
- **If we get a grand unification:** it’ll likely be a probabilistic control lens where planning, credit assignment, and exploration are one calculus. In that world, the field collapses to a handful of **primitives**, and today’s algorithms become **implementations** tuned to compute, safety, and data regime. You’ll call a library primitive instead of writing “Yet Another Advantage Estimator.”
- **Hardware and data regimes still bifurcate choices.** With massive compute and rich simulators, model-based planning can dominate; on edge devices or nasty real-world data, you still want reactive policies trained with off-policy data and conservative objectives.
- **Quality-Diversity won’t vanish.** You still need repertoire formation, robustness via degeneracy, and coverage in sparse-reward/open-ended settings. QD becomes the exploration module rather than a separate religion.

So no, the “vast majority” won’t be useless. The field will **compress**: fewer names, clearer abstractions, more plug-and-play. The dead weight is the ornamental hyperparameter cosplay. The keepers are the pieces that solve invariants: credit assignment, uncertainty, exploration, generalization, safety, and memory.
