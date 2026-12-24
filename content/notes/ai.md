# AI

Yes, partly. But there’s an annoying catch, because reality insists on being complicated.

The quote you pasted is basically right **for models trained only on polished artifacts**. If all you feed the system is papers, accepted code, and “winner” trajectories, then it mostly learns the visible positive manifold. It does **not** automatically learn the holes around it, which is where a lot of human taste lives. A 2026 case study of autonomous research attempts found repeated failures from “bias toward training data defaults,” “insufficient domain intelligence,” and “weak scientific taste,” which is almost exactly your negative-space complaint in lab coat form. ([arXiv](https://arxiv.org/pdf/2601.03315))

But agent swarms can get around that **if they generate their own negative space** instead of waiting for the internet to hand it to them.

Recent systems are starting to do exactly that. Google’s AI co-scientist uses a multi-agent “generate, debate, and evolve” setup with tournament-style self-improvement, and AI Scientist-v2 uses progressive agentic tree search rather than a single straight-line shot. OR-Agent goes even more explicitly in this direction: it organizes research as branching hypotheses with systematic backtracking, iterative experimentation, and reflections that accumulate lessons from failures. In other words, the swarm can create the missing corpus of “bad but informative” attempts by running them, criticizing them, and storing the traces. ([arXiv](https://arxiv.org/abs/2502.18864))

So the sharp answer is:

**Can swarms develop taste?**

Yes, but usually not from static pretraining alone. They need an **interactive loop** where they:

- try many paths,
- observe which ones fail and why,
- keep structured memory of those failures,
- and use judges or reward models that score intermediate decisions, not just final outcomes.

That last part matters a lot. OpenAI’s process-supervision work found that supervising intermediate reasoning steps significantly beat outcome-only supervision on hard math, and improved data efficiency too. That is basically “teach the model what a wrong turn looks like before the cliff, not after the splat.”

As for your distillation idea: **yes, distillation can absolutely transfer a kind of taste**. There is long-standing evidence from policy distillation that a smaller student can inherit an expert policy, and newer work on algorithm distillation shows exploration behavior can be transferred from oracle trajectories into LLMs. There is even very recent work showing that reasoning capability can be distilled from black-box model outputs by reconstructing synthetic traces, which again suggests that useful policy-level structure can be transferred to a later model. ([arXiv](https://arxiv.org/abs/1511.06295))

But the important caveat is this:

**You can only distill taste that the teacher system has already earned.**

If the teacher only read papers, then distillation mostly compresses polished-survivor bias.

If the teacher is a swarm that explored, failed, backtracked, and logged why, then distillation can compress something much closer to real taste.

That means there are really two different things people call “taste”:

**1. Retrospective taste**

“Which finished idea/paper/output looks promising?”

This is relatively learnable from large preference signals. A brand-new March 2026 paper, *AI Can Learn Scientific Taste*, trains on 700K matched pairs of higher- vs. lower-citation papers and reports that its judge beats strong LLM baselines, while targeted preference training preserved general capabilities. That is real evidence that some coarse scientific taste is learnable from community feedback. ([arXiv](https://arxiv.org/pdf/2603.14473))

**2. Procedural taste**

“What should I try next? Which avenue is a dead end? Which failure is fatal versus just annoying? When do I stop?”

This is much harder, because it depends on trajectories, constraints, and tacit domain knowledge that rarely appear in final papers. The same autonomous-research case study basically says papers omit the craft knowledge needed to get from hypothesis to working implementation. ([arXiv](https://arxiv.org/html/2601.03315v1?utm_source=chatgpt.com))

So the best architecture is not “pretrain on papers, then distill.” It is more like:

1. **Run a swarm in a real task environment** with branching, critique, tests, ablations, and backtracking.
2. **Store full trajectories**, including failed branches, near-misses, debugging notes, and reasons for rejection.
3. **Train judges/reward models** on pairwise comparisons and step-level feedback.
4. **Distill the resulting search policy** into a cheaper student for fast inference.
5. **Keep updating it**, because scientific judgment itself drifts over time. A 2025 study found researchers’ ratings of the same ideas changed over time, and gains from tuning to one fixed snapshot of human judgment could disappear once that drift was accounted for. ([arXiv](https://arxiv.org/abs/2511.04964))

So your intuition is good, just with a correction:

It is not enough to “distill taste into a later model.”

You need to **first build the teacher by exposing it to negative space**. The swarm is useful because it can manufacture that missing data through exploration. Distillation is then the compression step, not the magic ingredient.

The one-line version:

**Static models lack taste because the training set hides dead ends. Swarms can create the missing dead ends. Distillation can then compress that learned avoidance policy into a later model.**

Humanity finally invents a way to learn from mistakes at scale, and naturally the first thing it does is call it a “multi-agent framework.”
