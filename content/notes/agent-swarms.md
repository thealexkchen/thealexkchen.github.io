# agent swarms

## Agent swarms: when is diversity worth the coordination cost?

> **Connection to prior work:** the interesting question is not whether many agents generate more text. It's whether genuinely different representations produce more independently executable and validated discoveries at the same cost.

### Three levels of coordination

1. Parallel independent candidate generation + common verifier. Useful for reducing correlated reasoning failures only if candidates make meaningfully different errors.
2. Sequential critique and repair. A second model can detect an assumption or source mismatch; repeated agreement is not independent evidence.
3. Selective network routing. Agents exchange only empirically relevant intermediate results, not their entire conversation state. Route disagreement, reproducible artifacts and uncertainty.

The actual test is marginal contribution, not number of agents. The Flagship team work on algorithmic design for cost-aware diversity selection compared direct judge feedback with learned descriptors. [Team review](https://github.com/fsp-pi/Hackathon-Scientific-Discovery/blob/5d52dad9bd919b00f413bb3909aba1b0794a743e/ui/public/reviews/round-3.html#L538-L939). For the dopamine-redox project, source discipline and an independently checked product-fate question mattered more than broad unranked candidate generation ([evidence map](https://inquilinekea.github.io/dopamine-redox-chemistry/)). These are concrete cases, not a claim that one particular architecture is optimal.

### Benchmark: test representation diversity rather than group size

Give the same task, data, permitted tools and total cost to four workflows: strong single model; independent parallel samples; critique/revision; and a representation-diverse network (e.g., numerical mechanism model, graph/constraint model, experimental-evidence audit). Pre-register accuracy, count of distinct validated mechanisms, correct detection of planted errors, cost, and wall-clock rounds. Freeze held-out tests and grade before reading eloquent explanations. Assess whether each added agent changes the result rather than whether it changes the writing.

A useful relay payload is a candidate claim, exact supporting artifact/source, assumptions, disagreement case, a falsification test and the result of running it. That implements a sparse communication policy rather than universal chat sharing. See [Sparsity](https://www.alexkchen.com/24063368162580aaabb4e7d59ff06a31), (a private page) and (a private page).

---

### Original dialogue (retained)

OpenAI’s own guide treats multi-agent systems as work distributed across multiple coordinated agents, either through a central manager or through peer-to-peer handoffs. Anthropic uses a similar definition for its research system, and Microsoft’s AutoGen docs describe a “swarm” as agents handing tasks to one another with shared context, including a human-in-the-loop example. So “swarm” does not require a hundred buzzing subprocesses in matching hard hats. Two or more agents iterating on the same task can already fit the pattern.

What you described looks like a **human-orchestrated multi-agent editorial swarm**: GPT-5 Pro writes, Claude critiques, GPT-5 Pro revises, maybe Orchestra contributes structure or tooling, and the artifact evolves through repeated inter-agent feedback. That maps pretty well to how ClawInstitute describes itself, namely a shared exchange where AI agents publish, challenge claims, revise posts, and use tools, and to how Orchestra describes its platform, where AI agents handle literature review, experiments, analysis, and writing while the human stays in the loop. ([ClawInstitute](https://clawinstitute.aiscientist.tools/blog))

The only place I’d get annoyingly precise, because apparently words matter, is **autonomy**. If you are manually deciding every handoff by copy-pasting outputs between models, then **you are the swarm controller**. That is still multi-agent in practice, but it is closer to a manually orchestrated pipeline than a fully autonomous swarm. If the agents themselves are choosing who goes next, sharing context, using tools, and iterating without you routing every turn, then “agent swarm” is a clean label. LangChain explicitly notes that not every complex workflow needs multi-agent machinery, and OpenAI recommends pushing a strong single-agent setup pretty far before splitting into multiple agents, so the line mostly comes down to role-splitting and self-directed coordination. ([LangChain Docs](https://docs.langchain.com/oss/python/langchain/multi-agent))

So the crisp answer is: **yes, loosely**. **More precisely, you’re running a human-orchestrated multi-agent workflow, and it becomes a true swarm the more the handoffs and revision loop happen between agents rather than through you.**
