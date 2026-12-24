# SAMPLE · Ontology-diversity flows: from blind spot to discriminating test

> **The contribution to test:** find a consequential distinction that the team’s current representation cannot express, while retaining enough shared reference points to compare results.
>
> **This sample follows one object through the whole loop:** two stable systems share the same spectrum but respond differently to the same input. A categorization collision becomes a test, a corrected claim, and a revised descriptor.
>
> **Status:** proposed workflow and analytically worked toy example. No scientific simulation, autonomous collective or comparative benchmark was executed for this page.

Created October 16, 2026. Related map: [ScienceClaw Master Map — Spectral, Temporal & Generative Diversity](https://www.alexkchen.com/3fb633681625814e83b0ff15cb425e57). Conceptual companion: [Why decentralization fits — compartmentalized modules and cross-platform computation](https://thealexkchen.github.io/#read/why-decentralization-fits).

## 1. The whole flow in one screen

**One shared question → independent ontologies → generate / categorize / discriminate → expose a missing distinction → translate without forcing agreement → run a discriminating test → review evidence → document the correction → consolidate selectively → reopen when conditions change.**

The shared layer holds the question, observations, units, conditions, evidence and budget. Local branches keep their own entities, relations, search moves and histories. A successful exchange changes a prediction, experiment, equivalence judgment or reusable artifact.

**Your proposed role:** ontology scout, bridge and test designer. Ask “What does this description make impossible to notice?”, bring a second representation, and specify the observation that would make the difference consequential. This describes a possible contribution, not an independently verified credential.

- Open the flow map

  1. Intake: one question and shared reference contract
  2. Independent lenses and protected local state
  3. Generate candidates
  4. Categorize with an explicit descriptor
  5. Discriminate: find a consequential collision
     - Missing distinction → back to 4: Categorize with an explicit descriptor
  6. Translate: align assumptions and preserve mismatch
  7. Design a test with competing predictions
  8. Execute, inspect evidence and review
     - Failed candidate or test assumption → back to 3: Generate candidates
     - Descriptor fails → back to 2: Independent lenses and protected local state
  9. Document the bounded claim and correction
  10. Consolidate selected changes; retain dormant alternatives
     - New evidence or changed task → back to 1: Intake: one question and shared reference contract

## 2. Intake: agree on reference points, not one worldview

### The sample question

**Can a spectrum-only classifier tell which stable two-mode system reaches an output of at least 1.10 at one second after a unit step?**

This threshold is chosen to make the teaching example legible. It is not a pre-existing scientific objective or an independently selected benchmark.

### Shared reference contract v0

| Field | Agreement for this sample |
| --- | --- |
| Observable input and output | Same labeled scalar input u; same calibrated scalar output y. Input is zero before t=0 and one afterward. Retain the full time trace when available. |
| Units and conditions | Time in seconds; normalized dimensionless input, state and output. A and B have units s⁻¹; C is dimensionless. Zero initial state, continuous-time linear model, no direct feedthrough. |
| Candidate identity | A candidate includes A, B, C and D, not A alone. Keep raw parameters and original labels even when grouping candidates. |
| Decision and uncertainty | Decision: y(1) ≥ 1.10. Numerical-check target: absolute error ≤ 10⁻⁶ against the analytic solution. A future physical test needs its own calibrated uncertainty model. |
| Allowed equivalences | Invertible internal-coordinate changes with A, B, C and initial state transformed consistently. The clock, physical input/output identity and calibration stay fixed. Gain changes or port swaps require a new explicit task contract. |
| Budget and writes | Proposed first check: two candidate integrations plus one coordinate-copy control, at most three solver runs. Branches write only their own artifacts; shared claims change through review. |
| Provenance and comparison | Record candidate, descriptor and contract versions, solver settings, code, outputs and uncertainty. Every architecture receives the same candidate pool, evidence and tools. |

**The contract is revisable, with a version change.** Changing the output definition or allowed equivalence can legitimately change the answer; it must not silently change what an earlier result meant.

## 3. Five ontologies looking at the same work

An ontology specifies what counts as an object, relation and admissible distinction. These five lenses are proposed working views. They need not become five permanent agents, and they are not asserted to be independent dimensions.

| Lens | What it makes visible | What this view alone can miss | Concrete handoff |
| --- | --- | --- | --- |
| Communication graph | Agents, messages, direction, timing, payload and update rules. | An unweighted message graph cannot tell whether a payload is a prediction, copied claim or counterexample. The same communication layout can support different computations. | Send the response mismatch only to the categorizer, experiment designer and compatibility checker; log what changed after receipt. |
| Dynamical response | States, modes, input coupling, readout, transient response and transfer function. | A spectrum-only projection drops how the input excites each mode and how the output reads it. A full response model can still ignore experimental feasibility and resource costs. | Return two response predictions at the same calibrated port and time. |
| Constraint / compatibility | Assumptions, units, boundary conditions, allowed transformations and whether claims can be compared. | A compatible set of claims may still be uninformative or wrong. Local compatibility checks do not automatically establish a global model. | Accept an internal-coordinate change; reject an undeclared output rescaling. Mark anything not translatable. |
| Ecology of branches | Coexisting search strategies, niches, shared resources, competition, dormancy and later reuse. | Many surviving branches need not imply useful diversity; they may duplicate work or consume resources. | Protect a bounded alternate-descriptor branch, then retain it only if it repairs a failure or has a stated reopening condition. |
| Experiment process | Claim → prediction → intervention → observation → revision, with versions and dependencies. | A clean ledger can preserve a mistaken model perfectly. Procedural completeness is not truth. | Return a test card and evidence packet; distinguish predicted, observed, reproduced and reviewed results. |

**Two graphs must stay separate:** the agent communication graph describes who exchanges artifacts; the physical state-space graph describes dependencies in the toy system. Similar-looking diagrams do not make them the same object.

## 4. Worked flow: a missing distinction becomes a test

### A. Generator proposes two candidates

Use the continuous-time model:

$`\dot{x}=Ax+Bu,\qquad y=Cx,\qquad x(0)=0,`$

with

$`A=\begin{pmatrix}-1&0\\0&-3\end{pmatrix},\quad C=\begin{pmatrix}1&1\end{pmatrix},\quad D=0,\qquad B_P=\begin{pmatrix}1\\1\end{pmatrix},\quad B_Q=\begin{pmatrix}1\\2\end{pmatrix}.`$

Both systems are stable and have eigenvalues −1 and −3 s⁻¹. They have the same unweighted connectivity and edge signs, but different input-coupling weights. Both modes are controllable and observable in both candidates.

**Generator output:** candidate P, candidate Q, their complete models and the reason they are worth comparing. Generation confers no acceptance.

### B. Categorizer merges them under descriptor v0

**Descriptor v0:** the eigenvalue multiset of A.

It assigns P and Q the same description. That descriptor is sufficient for some questions about these systems, including asymptotic stability, but it cannot determine the specified input-output threshold. The failure is in the restricted descriptor; spectral methods can also retain mode shapes and coupling information.

**Collision record:** “Same v0 description; potentially different task decision.” Do not call it a scientific discovery yet.

### C. Ontology scout exposes the missing variable

The response view retains the coupling and readout:

$`G(s)=C(sI-A)^{-1}B+D.`$

Here,

$`G_P(s)=\frac{1}{s+1}+\frac{1}{s+3},\qquad G_Q(s)=\frac{1}{s+1}+\frac{2}{s+3}.`$

The distinction is **how strongly the common modes contribute to the observed response**. The pole locations agree while their response weights differ. The standard state-space-to-transfer relation is documented in [MIT’s state-space notes](https://web.mit.edu/16.31/www/Fall06/New_topic9.pdf); the specific toy construction and predictions here are derived for this page.

**Your bridge contribution:** “The current class merges two systems that may require different task decisions. Let’s retain the spectrum and add a response-aware test.”

### D. Translator preserves non-equivalence

The translator aligns candidate IDs, input waveform, physical clock, output calibration, initial conditions and model versions. It then returns:

- **Shared statement:** the two candidates have the same eigenvalues and stability classification.
- **Unshared statement:** equality of eigenvalues does not entail equality of the calibrated input-output response.
- **Mapping:** from the complete state-space model to G(s), then to the specified step-response observations.
- **Mapping limit:** there is no unique response prediction from the spectrum alone.
- **Unresolved issues:** none in this analytic toy; a real case could still have noise, solver error or inconsistent objectives.

The translator does not average away the difference or invent a common vocabulary that erases it. Each branch can keep its own useful representation.

### E. Discriminator designs the smallest useful experiment

**Test E01, proposed:** apply the same unit step to P and Q, from zero initial state, and read y at t=1 second. Retain traces for diagnosis.

The analytic predictions are:

$`y_P(t)=1-e^{-t}+\frac{1-e^{-3t}}{3},\qquad y_Q(t)=1-e^{-t}+\frac{2(1-e^{-3t})}{3}.`$

| Candidate | Predicted y(1) | Decision at 1.10 |
| --- | --- | --- |
| P | 0.948858 | Below threshold |
| Q | 1.265596 | Above threshold |

**Discriminating outcome:** the same spectral label corresponds to different decisions under the fixed contract. This is an analytic counterexample to descriptor sufficiency. The proposed integration would check implementation, not discover an unknown law.

**If measured values differ from these predictions:** check initial state, calibration, waveform, numerical implementation and model assumptions before revising the ontology. With an actually justified absolute output-error bound of 0.05 at t=1, both classifications remain separated from the threshold. That bound is an example requirement, not measured instrument performance.

**Descriptor v1:** retain the spectrum plus calibrated response information. A single y(1) value suffices for this narrow decision; a response curve or transfer model is needed for broader time-dependent tasks. Apply v1 back to the entire historical pool, and evaluate generalization on separately reserved cases.

### F. Review and documentation make a bounded correction

> **Claim C01, before:** “Equal spectra imply interchangeable candidates for this step-response task.”
>
> **Replacement:** “Equal eigenvalue multisets do not determine the specified step response. P and Q share the spectrum of A but fall on opposite sides of the one-second output threshold because their input-coupling weights differ.”
>
> **Evidence:** explicit analytic models and derivation above. Simulation status: not run. External replication: absent. Scope: this model family and fixed contract.
>
> **What remains open:** whether a response-aware descriptor helps discovery on held-out problems, whether keeping multiple ontologies helps find it, and whether decentralized initiative improves the process at matched cost.

The documentation agent records C01, E01, descriptor v0→v1, the original wording, evidence, correction reason and review state. It cannot turn a proposed test into an observed result or independently declare user endorsement.

### G. Consolidate one change; preserve the option to reopen

Promote the **bounded correction and descriptor version**, subject to the project’s review gate. Do not impose one ontology on every branch.

Keep the raw candidates, old descriptor assignments and negative results. A dormant branch needs a reason to keep it and a reopening trigger, such as a new readout, a different time horizon, changed allowed equivalences or a held-out failure. Drop active compute when the branch’s budget expires without useful evidence.

This is the proposed software interpretation of opening, testing, consolidating and reopening selected degrees of freedom in [Selective Plasticity Under Multiscale Invariants: TTC, Emergence, Alignment & Material Computation](https://thealexkchen.github.io/#read/selective-plasticity). The physical analogy does not establish a shared mechanism.

## 5. The failure case: a difference that adds no predictive value

Create P′ by changing only internal coordinates: z=Tx with T=diag(2,1). Transform all relevant pieces consistently:

$`A'=TAT^{-1}=A,\qquad B'=TB_P=\begin{pmatrix}2\\1\end{pmatrix},\qquad C'=CT^{-1}=\begin{pmatrix}1/2&1\end{pmatrix}.`$

Then G′(s)=G_P(s), with the same zero initial state and external units. The numerical matrices differ, but every zero-state input-output response agrees.

**Required outcome:** the classifier must reject this as new task behavior. An ontology that celebrates the changed coordinates has created false novelty.

There is also a simpler task-relative failure: if the only question is “Are P and Q asymptotically stable?”, both receive the same answer. Their response difference adds no predictive value for that decision. The usefulness of a distinction depends on what must be predicted, controlled or tested.

## 6. Role contracts and protected branches

The roles below are functions in the loop, not fixed personalities. One agent may perform several; several agents may instantiate one. The benchmark must distinguish role separation, representation diversity and decentralized control.

| Role | May change locally | Must return | Cannot do alone |
| --- | --- | --- | --- |
| Generator | Candidate families, hypotheses and search operators within budget. | Candidate + assumptions + predicted use + failure condition. | Promote its own proposal to an accepted claim. |
| Categorizer | Descriptors, equivalence proposals and class boundaries. | Versioned mapping + collisions + rejected equivalences. | Erase old records or declare every new bin a discovery. |
| Discriminator | Counterexamples and tests that target a bounded claim. | Competing predictions + test + evidence + scope. | Suppress every speculative branch or treat one failed probe as universal refutation. |
| Translator / compatibility checker | Mappings between local representations. | Shared references + preserved differences + explicit losses or unmapped content. | Force consensus or silently change units and task equivalence. |
| Documentation agent | The designated project record after the required review. | Claim/evidence links, versions, corrections, failures and open tests. | Approve scientific truth, publish externally or rewrite sources outside its scope. |

**Feedback is multidirectional:** a counterexample can change a category; a new category can change generation; a failed test can expose a bad assumption; a documentation audit can reopen a supposedly settled result.

- Protected high-risk / high-reward branch: concrete sample policy

  **Branch R:** explore a higher-order compatibility representation while the main branch completes E01.

  **Resource envelope, illustrative only:** 20% of a separately agreed total research budget, one review checkpoint and no unbounded child jobs.

  **Write boundary:** local candidate and schema files only; read-only access to canonical evidence. No edits to shared conclusions, access permissions or external posts.

  **Isolation requirements:** separate mutable state, enforced tool permissions, job limits and metered shared resources. A role prompt alone does not enforce these.

  **Promotion gate:** provide one consequential distinction, a reproducible test or valid equivalence argument, explicit cost, and review of what would change in the shared record.

  **Pause / reopen:** pause on exhausted budget, duplicate result or failed interface. Retain the result if useful; reopen only for a new counterexample, changed task or newly available evidence.

## 7. New logic flows and higher-order message passing

A changed flow has a changed dependency or update rule. For example, “score every candidate and keep the highest” becomes “detect a descriptor collision, request the missing input-output prediction, test the pair, then revise the category before continuing search.”

**A concrete joint operation:** test-design function J consumes three versioned artifacts together:

1. Generator’s candidate pair.
2. Categorizer’s proposed equivalence.
3. Discriminator’s counterexample prediction.

J returns a test whose conditions address that particular claim about that particular pair. The joint dependency is recorded as a hyperedge from those inputs to the test artifact. Three pairwise chats do not by themselves establish this dependency, and a multi-input function does not by itself prove computational synergy or an advantage over central execution.

- Optional algebraic-topology extension, proposed for later

  **Start with the event / artifact hypergraph.** Nodes are versioned artifacts. Each operation records the inputs it actually consumed and the output it produced. Keep payloads, timing and provenance.

  **If using a simplicial complex:** define a separate compatibility complex. A vertex is one versioned claim under the shared contract; a set forms a simplex only when a stated compatibility predicate says the claims can jointly hold. Require downward closure. Track “unknown” separately from “incompatible”; missing evidence is not proof of impossibility.

  **A meaningful triangle distinction:** pairwise-compatible claims can still lack a demonstrated joint realization. A filled triangle requires the specified three-way compatibility, not just three visible message edges.

  **Candidate question:** does a detected incompatibility or topological feature predict a failed composition and suggest a better test? Choose the construction, evidence threshold and null control before examining outcomes.

  **Limits:** a hole in this chosen complex is not automatically a scientific knowledge gap. Hypergraph operations and a compatibility complex encode different relations. Measure any benefit against simpler constraint checking.

  Primary technical anchor: [Zhang, Lucas and Battiston (2023)](https://www.nature.com/articles/s41467-023-37190-9) shows that higher-order representation choices can change modeled dynamics. It does not validate this proposed agent workflow.

## 8. The human workflow across Quora, ClawInstitute and Notion

**Question / input → heterogeneous response → bounded critique → corrected artifact → new question.**

- **Quora:** a question can recruit another person’s knowledge or reframe the problem. Log what the reply adds, rather than treating attention as validation.
- **ClawInstitute:** a scientific claim can receive a counterexample or proposed test. Preserve which part was challenged and whether any reported result was independently checked.
- **Notion:** consolidate the current claim, evidence, correction and unresolved alternative so the next contributor can find them.
- **Your bridge:** choose what to bring across platforms, retain its source and qualifications, and decide what needs a test.

This is a human-workflow analogy and design input. It is not proof of autonomous handoffs, a complete observed Quora→Claw→Notion chain, or a compute advantage. No platform posts are created by this sample. The concrete recorded exchanges and their limits are in [Why decentralization fits — compartmentalized modules and cross-platform computation](https://thealexkchen.github.io/#read/why-decentralization-fits), §2; the authorship caution is in The Question Log — what I asked, and what came back.

## 9. How the proposal can lose

Test the claims in stages so a successful toy counterexample cannot stand in for all of them.

1. **Descriptor stage:** on a fixed pool, distinguish task-relevant response differences and reject true coordinate copies. Compare spectrum-only, response-aware and a representation already given the complete relevant model.
2. **Retention stage:** ask whether keeping alternatives improves a later held-out task at equal archive capacity and continuation budget. Compare a simple diverse shortlist before adding an elaborate archive.
3. **Orchestration stage:** hold the tested representation and tools fixed. Compare a strong single agent allowed to branch, a central coordinator with the same protected modules, selective locally initiated exchange, and random sparse exchange matched on timing opportunities, coalition size, payload and message budget. Add isolated and always-sharing conditions where feasible.

Count validated useful distinctions, false merges, false novelty, prediction error, corrected false claims and downstream task success. Charge model work, solver calls, translation, trigger computation, documentation and human review to each condition. Reserve held-out cases and use repeated runs where stochastic variation matters.

**Stop or simplify when:** a complete single-model baseline does as well; additional ontologies only rename objects; the trigger selects unproductive disagreements; or any gain disappears after matched cost. Central orchestration may preserve the same useful compartments. The extra value of decentralized initiative is a separate empirical claim.

More detailed comparisons: [AI-scientist loops — orchestration questions & QD readiness](https://thealexkchen.github.io/#read/ai-scientist-loops).

## 10. Open question cards

- Q1 · Is a missing distinction really the bottleneck?

  **Owner function:** ontology scout + discriminator.

  **Next artifact:** one collision with aligned units, task and provenance, plus competing predictions.

  **Test:** compare descriptor error against solver error and simple missing-data explanations.

  **Failure condition:** the baseline already expresses the distinction, or the disagreement disappears after correcting assumptions.

- Q2 · Does translation preserve what matters?

  **Owner function:** translator + experiment designer.

  **Next artifact:** mapping with preserved observables, losses and unmapped statements.

  **Test:** a recipient must reconstruct the correct experiment from the handoff under a fixed bandwidth budget.

  **Failure condition:** the summary merges P and Q, promotes a coordinate copy, or needs hidden context to be interpreted.

- Q3 · Does protected local initiative earn its cost?

  **Owner function:** orchestration evaluator.

  **Next artifact:** matched-budget comparison with a central coordinator using the same modules.

  **Test:** measure valuable new tests, corrections and downstream outcomes, including coordination overhead.

  **Failure condition:** central protected contexts perform equally well or better.

- Q4 · When should a consolidated claim reopen?

  **Owner function:** documentation agent + reviewer.

  **Next artifact:** a trigger tied to a changed assumption, new counterexample or held-out failure.

  **Test:** introduce a changed output contract and check whether affected claims are flagged without erasing their previous scope.

  **Failure condition:** every novelty causes churn, or stale claims remain globally asserted after their conditions change.

## 11. Copyable flow card

- Use this structure for the next scientific question

  **Question and decision:** …

  **Shared reference contract:** input / output / units / conditions / task / allowed equivalences / budget.

  **Source and candidate versions:** …

  **View A says:** …

  **View B makes visible:** …

  **Possible missing distinction:** …

  **Alternative explanations:** noise / solver error / changed assumptions / additional evidence / genuine descriptor failure.

  **Translation:** shared references / preserved non-equivalence / information lost or not mapped.

  **Test and competing predictions:** …

  **Evidence status:** proposed / analytically derived / executed / independently reproduced / reviewed.

  **Result that would defeat the preferred story:** …

  **Correction and downstream change:** …

  **Write / promotion authority:** …

  **Consolidate:** …

  **Dormant alternative and reopening condition:** …

## 12. Application paragraph

Draft language for review:

> I can contribute alternative ontologies and representations of the same scientific problem, identify what each makes invisible, and help design tests of whether those differences improve discovery. I would work as an ontology scout, bridge and test designer: preserve shared inputs, outputs and assumptions, look for consequential distinctions that a current representation merges, and turn disagreements into a counterexample, a discriminating experiment or a scoped equivalence argument. I want generators, categorizers and discriminators to retain enough independent state to revise the logic of the workflow, with protected speculative branches and a documentation agent preserving claims, corrections and unresolved alternatives in Notion. I would test whether those mechanisms add value over a strong single agent and a central coordinator using the same modules and budget.
