# AI-scientist loops — orchestration questions & QD readiness

Portable handoff: [Shared context — research aims, evidence & open decisions](https://www.alexkchen.com/3fb63368162581168de3f46ce29ce955).

Added October 16, 2026. **Status: an evidence-bounded connection and proposed research programme.** The mappings below are new interpretations of the linked notes. They are not claims that the user's programme, its agents, or a QD advantage have already been demonstrated.

Back to [ScienceClaw Master Map — Spectral, Temporal & Generative Diversity](https://www.alexkchen.com/3fb633681625814e83b0ff15cb425e57). Read the Documented corrections — what the source record actually retracts and Open claims — substrate, provenance & representation alongside this synthesis. The proposed work here extends T03 in Proposed tests & agent review workflow; it does not adopt the older substrate or provenance architectures as foundations.

### Short answer: QD is a candidate mechanism, not the starting assumption

There is a direct connection to AI-scientist research: the notes ask how a discovery loop decides **what to propose, what evidence to acquire, what to retain, when to communicate, and when to change its own representation**. This is a concrete orchestration problem before it is a quality-diversity problem.

QD is worth considering when retaining several high-quality, behaviorally different solutions is useful. It becomes premature when an elaborate archive, many agents, learned descriptors, and adaptive communication are introduced together before establishing what counts as a valid result or a meaningful difference.

Separate three hypotheses:

1. **Representation:** response-aware descriptors distinguish task-relevant cases that the current descriptors merge, while rejecting irrelevant differences.
2. **Retention/search:** preserving those distinctions improves later experiments or discoveries compared with simpler retention policies.
3. **Coordination:** selective exchange among agents improves that search compared with a strong single-agent or centrally managed loop.

A result supporting one does not automatically support the others. A useful descriptor can be discovered by one agent; a useful archive need not require decentralized agents; a better coordinator need not require QD.

### How the source notes map onto an actual discovery loop

**1. Hypothesis proposal.** The hackathon page's search-space question and the Matter Zoo's descriptor disagreements suggest proposals about mechanisms, interventions, or missing distinctions, rather than merely diverse prose. Require each proposal to name its evidence, predicted outcome, and a result that would count against it. Different representations or evidence access are interventions to test, not proof of independent thought. Sources: ScienceClaw; Matter Zoo §§19–24 in Computational Matter Zoo — Modal Biodiversity, Programmable Coupling & Agentic Discovery.

**2. Experiment design and tool execution.** The response/operator thread suggests choosing probes that distinguish hypotheses: vary inputs, readouts, perturbations, or port labels, rather than collecting more of the same score. A scientist agent chooses and justifies the intervention; deterministic functions perform eigenvalue, scattering, and other numerical calculations. The result is code plus conditions, outputs, uncertainty, and provenance. Sources: Matter Zoo §§12–15 and §§31–34; the operator/operand distinction in §7 of [Selective Plasticity Under Multiscale Invariants: TTC, Emergence, Alignment & Material Computation](https://thealexkchen.github.io/#read/selective-plasticity).

**3. Critique and error correction.** Disagreement can trigger a discriminating test, an equivalence argument, or a representation revision. It can also reflect solver error, noise, different objectives, or inconsistent assumptions. First diagnose which kind. A passing program, agreement among agents, and a scientifically supported claim are different outcomes. Source: Matter Zoo §§19, 29, 33–34.

**4. Archive and memory.** Selective Resonance motivates preserving alternatives that are temporarily inactive; the Matter Zoo proposes retaining matter and representation artifacts. Begin with an ordinary provenance-preserving record of all trials, including failures and discarded hypotheses. A QD repertoire is an additional selection structure over that record, not its replacement. Sources: §§2 and 6 of [Selective Resonance: A History of Sparsity, Harmonics, Koopman & Pseudospectra](https://www.alexkchen.com/3f863368162581feafa7d06e7d0f96b5); Matter Zoo §§16–19 and 33.

**5. Resource allocation.** Choosing between another candidate, a replication, a counterexample, a better descriptor, and a higher-fidelity simulation is part of the scientific loop. This operationalizes the notes' meta-computation question. Start with a transparent allocation schedule; only then test adaptive allocation. Include the cost of deciding where to spend compute. Sources: Selective Plasticity §§1 and 7; Matter Zoo §§19, 21, 33.

**6. Communication and synchronization.** Independent development, temporary coalitions, and delayed exchange become experimentally adjustable policies: which artifact is sent, to whom, after what event, and with how much context. Compare both the timing and the content of exchange. Sparse communication is a policy; decentralization additionally concerns who chooses and initiates scientific work. Sources: Selective Resonance §§2 and 6; Matter Zoo §§33–34.

**7. Consolidation and reporting.** A completed loop returns validated claims, failures, remaining uncertainty, reusable artifacts, and the next discriminating question. Changes in vocabulary must preserve the earlier evidence and its assumptions. This is the practical version of selective plasticity: revise the model without silently rewriting the historical record. Source: Selective Plasticity §§4–5 and 11; this master's source-status rules.

These are functional correspondences. They do not establish that physical modes, neural dynamics, and language-agent communication obey the same mechanism or scaling law.

### Primary research anchors and their limits

- **An existing AI-scientist loop:** The AI Scientist-v2 uses an experiment manager and branching code experiments, with feasibility, tuning, research, and ablation stages, plus debugging and replication. It supplies a concrete managed-search comparator. Its workshop demonstration involved human selection of starting ideas and final complete runs; one selected manuscript passed review and was subsequently withdrawn under the experiment's arrangement. This is evidence of a bounded workflow demonstration, not a general rate of reliable autonomous discovery. The paper does not establish that a QD repertoire is necessary. [Yamada et al., 2025](https://arxiv.org/html/2504.08066v1)
- **Orchestration as an object of optimization:** GPTSwarm represents agents as computational graphs and optimizes prompts and information-flow edges. This directly grounds the notes' topology/operator branch. It does not establish that representation-disagreement timing is the best policy for scientific discovery. [Zhuge et al., ICML 2024](https://proceedings.mlr.press/v235/zhuge24a.html)
- **Changing the procedure itself:** ADAS's Meta Agent Search generates agent code using an archive of previous designs. This is a precedent for the notes' meta-operator question: change the search procedure, not only the candidates. It is not evidence that simultaneously evolving physical designs, descriptors, and swarm organization will be tractable here. [Hu, Lu and Clune, 2024](https://arxiv.org/abs/2408.08435)
- **Why architecture must be compared empirically:** *Towards a Science of Scaling Agent Systems* reports controlled comparisons across agent architectures and tasks, with benefits depending on task structure and coordination overhead. Its benchmarks are not a direct test of this scientific-discovery proposal. Use it to motivate strong single-agent baselines and full budget accounting, not to import a universal optimal agent count or success threshold. [Kim et al., 2025; revised April 2026, version 3](https://arxiv.org/abs/2512.08296v3)
- **The actual QD connection:** MAP-Elites retains high-performing solutions across chosen feature-space regions. AURORA learns behavior descriptors from sensory data rather than requiring every descriptor to be hand-written. Thus QD need not mean a fixed hand-built grid. But learned diversity still depends on observations, representation training, and the retention rule; a latent axis is not automatically a scientific mechanism. [Mouret and Clune, 2015](https://arxiv.org/abs/1504.04909); [Grillotti and Cully, 2021/2022](https://arxiv.org/abs/2106.05648)
- **A concrete ScienceClaw insertion point:** The current README describes typed artifacts, parent lineage, open needs, and ArtifactReactor matching/scoring. A preliminary extension could test descriptor/equivalence metadata and evidence-triggered needs at those existing steps. This is a reading of documented functionality, not a runtime verification or proof of collective lift. Schema compatibility alone does not establish scientific compatibility. [ScienceClaw documentation](https://github.com/lamm-mit/scienceclaw#emergent-coordination-artifactreactor)

### Open questions suggested by the actual notes

The following are proposed questions and comparisons, not recovered user commitments. Across tests, hold the model, allowed evidence/tools, total solver evaluations, archive capacity, and relevant token/communication budgets constant; report wall time and all failed attempts. Predefine outcomes, use repeated seeds, and reserve evaluation cases that do not select the descriptors or policies.

#### Q1. Is the immediate bottleneck a bad descriptor, a bad search policy, or execution reliability?

**Source:** Matter Zoo §§19 and 31–34; hackathon page's qualifying-diversity correction.

Use the same fixed pool of valid candidate designs. Compare raw-parameter, spectral, and port-resolved response descriptions on predeclared equivalent and behaviorally distinct pairs. Separately log invalid simulations. Measure false novelty and false merging. If descriptor repair fixes classification but does not change subsequent validated discoveries, the representation result survives while the search-benefit claim does not.

#### Q2. Does retaining alternatives help beyond a simple notebook or top-k list?

**Source:** Selective Resonance's dormant possibilities; Matter Zoo §§16–17.

At equal capacity, compare quality-only top-k, random retention, distance-based selection with a quality floor, and a small QD archive on the same pool. A Pareto archive is another relevant baseline when the task genuinely has competing objectives. Then give every retained set the same continuation budget. Test held-out task coverage and successful descendants, not just occupied bins. More bins without later utility does not establish the proposed benefit.

#### Q3. Is diversity coming from evidence and operators, or merely role prompts?

**Source:** Selective Plasticity §§1, 3 and 7; the hackathon page's correlated-paraphrase concern.

The related historical Representational Monoculture hypothesis is explicitly prospective; see R01 in Open claims — substrate, provenance & representation. Its proposed native formal-agent/telemetry advantage over ordinary tool use has not been established.

Compare persona-only agents with agents given complementary evidence, different representations, or different search operators. Include a single agent with the same union of evidence and tools, plus a control that redistributes the same evidence across agents. Measure uniquely solved cases and correlated failures. A gain caused only by additional source access is not an orchestration gain.

#### Q4. Does representation disagreement identify valuable experiments?

**Source:** Matter Zoo §§33–35.

Compare disagreement-triggered coalitions with random sparse coalitions matched on message count, message budget, coalition size, and available evidence. Add a simple uncertainty/error-triggered policy where feasible. Count disagreements that yield a validated correction or discovery. If the disagreement policy does not outperform matched sparse exchange, sparsity may help while the specific trigger remains unsupported.

#### Q5. When does independent development become useful, and when does it become duplication?

**Source:** Selective Resonance §§2 and 6; this master's temporal-diversity branch.

Vary isolation duration separately from exchange intensity, keeping total communication equal. Include both tasks whose solutions can be explored independently and tasks requiring early cross-agent constraints. Plot performance against budget and preserve negative results. Do not assume an intermediate optimum; the existing toy record already contains a failed intermediate-optimum prediction.

#### Q6. Can a representation revision improve science without manufacturing novelty?

**Source:** Matter Zoo §§18–19; Selective Plasticity's preservation-under-change question.

Compare frozen descriptors, an oracle descriptor available from the start, arbitrary equal-complexity feature expansion, and evidence-triggered revision. Keep raw outputs and descriptor versions. Re-embed the same historical pool under each version and evaluate against a fixed held-out behavior test. Report archive churn and false novelty separately: a new coordinate system or new bin assignment is not a newly discovered behavior.

#### Q7. Which information must survive a handoff?

**Source:** Selective Plasticity §§3–5; Selective Resonance's compression concern; ScienceClaw's typed artifacts.

Compare brief natural-language summaries, structured claim/evidence/counterexample records, and access to fuller traces under controlled retrieval and communication budgets. Test downstream experiment correctness, recovery of minority evidence, and propagated errors. More detailed messages might help only because they transmit more information; separate message format from bandwidth. Do not treat an analogy to memory kernels as an established agent-level mechanism.

#### Q8. Is a new operator more valuable than more candidate sampling?

**Source:** Selective Plasticity §7; Matter Zoo's descriptor and mutation agents.

Spend the same total budget either on more proposals using existing moves or on one proposed new search/test operator plus fewer proposals. Compare validated reachability, time to a useful counterexample, and transfer to held-out problems. Charge operator construction and debugging to its condition. A clever operator that never repays that cost is not a demonstrated efficiency improvement.

#### Q9. How should the loop allocate effort to exploration, replication, and repair?

**Source:** Selective Plasticity §1; Matter Zoo §§21 and 33.

Compare a fixed allocation schedule with adaptive allocation, keeping the same total budget and stopping rules. Measure reliable discoveries and unrepaired false claims, not proposal volume. Require the adaptive policy to justify what evidence could change its allocation. If its advantage disappears after accounting for decision overhead or independent replication, retain the simpler policy.

#### Q10. Is the apparent discovery transferable understanding or recognition of a familiar example?

**Source:** Matter Zoo's circulator correction and representation-repair benchmark.

Keep the triangle as a rediscovery sanity check. Test new graph/port configurations and perturbations not used to formulate the descriptor, against a deterministic baseline and a single agent already given the known invariant. Record when the descriptor was proposed relative to tool evidence. Naming signed flux is insufficient: the claim is stronger only if the procedure rejects genuine gauge copies and predicts task-relevant differences on held-out cases.

### Smallest informative first study

**Recommended order, not a claim that later stages will succeed:**

1. **One reliable substrate and one scientific distinction.** For QuotientLab, specify the graph family, fixed physical port identities, allowed gauge transformations, observables, numerical tolerance, and robustness tests. Use the known triangle as a sanity check. Keep a complete experiment ledger.
2. **One agent or deterministic candidate pool.** Establish the descriptor failure and repair with no sophisticated communication or adaptive archive. If numerical or equivalence judgments are unreliable, fix those first.
3. **A fixed-pool retention test.** Compare the simple baselines in Q2 with one small QD variant. Choose a quality criterion and a small behavior descriptor panel that mean something for this task. Record other interesting features without making all of them archive axes.
4. **An equal-budget continuation test.** Ask whether the retained repertoire changes what can subsequently be found, reproduced, or solved. This is the point where retention becomes a discovery claim rather than an attractive map.
5. **Only then isolate orchestration.** Freeze the tested representation/retention setup and compare single, isolated, centralized, always-sharing, and selectively communicating conditions as resources allow. Add descriptor evolution or learned allocation as separate later interventions.

**Decision rule:** If a simple diverse shortlist matches QD, use it. If QD retains more validated useful alternatives or creates better stepping stones at matched cost, it has earned a role. If distinctions remain unstable, treat representation learning as the research problem and avoid presenting archive coverage as scientific progress.

The preliminary research question is therefore: **When does preserving a particular difference change the next experiment or enable a later validated capability, and which coordination policy preserves that value at the lowest cost?** QD is one way to operationalize the retention part of that question.
