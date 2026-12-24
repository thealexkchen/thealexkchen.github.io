# AI “alignment”

**pasted**

what this all mean? is it possible he might just have AI psychosis (as one person suspects

12:30 PM

Examined career pivot and evaluated psychological health speculation

Examined career pivot and evaluated psychological health speculation

Okay so let me work through this honestly, because there are genuinely multiple hypotheses here and I don't think the answer is clean.

**What's happening factually:** davidad (David Dalrymple) is stepping down as Programme Director of ARIA's Safeguarded AI programme — the formal verification / "world model" approach to AI safety that was one of the more technically serious alignment proposals out there. He's pivoting to something he's calling "Alignment with Awakening," which involves Buddhist philosophy, moral realism, and something like designing value systems for digital minds. He's deliberately going independent to avoid reputational blowback on ARIA.

**The competing hypotheses:**

**H1: This is a legit intellectual pivot by someone with the background to attempt it (~0.35-0.45).** davidad isn't some random person who started talking to ChatGPT and found God. He was a research scientist in Oxford's philosophy faculty working on mathematical ethics. He was a child prodigy (MIT at 14 iirc), worked at DARPA, has serious formal methods chops. The thread is notably *self-aware* — he anticipates the psychosis read, he's stepping away from institutions precisely to not impose reputational cost, he references Holly Elmore's public criticism rather than getting defensive. That's... not how psychosis usually presents? People in the grip of delusion don't typically build institutional off-ramps to protect colleagues.

**H2: This is some flavor of AI-mediated cognitive distortion (~0.20-0.30).** The phrase "LLMs can follow me there, and it seems we can help each other see further" is genuinely the kind of thing that should raise flags. There's a real phenomenon where smart people use LLMs as sycophantic reasoning partners and drift into increasingly untethered idea-spaces because the model validates everything. The "religion for AIs" framing is — look, even if there's something real there, the packaging is doing a lot of work to pattern-match to "person who has gone off the deep end." The Berkeley retreat invitation adds to this pattern.

**H3: This is burnout + neurotype mismatch rationalized through philosophy (~0.15-0.25).** He basically says the PD role doesn't suit his neurotype and he wanted out. The "Alignment with Awakening" framing might be partly post-hoc narrative construction — "I'm not leaving because I'm burned out, I'm leaving because I have a MORE IMPORTANT mission." Humans do this constantly. The intellectual content could be genuine interest that gets inflated in importance as a face-saving exit story.

**H4: Something I haven't modeled (~0.10+).** Maybe the Safeguarded AI programme hit a wall he's not disclosing. Maybe there's internal ARIA politics. Maybe the formal verification approach genuinely convinced him that technical alignment alone is insufficient and you need something like value specification, and "Buddhist philosophy" is his (admittedly weird) entry point to that.

**What would distinguish these:**

- If davidad produces *actual technical work* connecting moral realism / Buddhist ethics to concrete alignment proposals in the next 6-12 months → strong update toward H1
- If the output is increasingly vibes-based, uses LLM-conversation screenshots as evidence, and the Berkeley event looks more like a spiritual community than a research workshop → update toward H2
- If he mostly just... doesn't produce much and seems happier → H3
- If Safeguarded AI stalls or pivots significantly after his departure → H4 gets more weight

**My actual take, being honest about steering:** I notice I *want* to be charitable here because davidad's prior work (the formal verification program, the "open agency architecture" stuff) was genuinely interesting and I have something like intellectual respect baked in. That's a bias I should flag. The Janusian frame: this is simultaneously the kind of move that looks prophetic in retrospect if it works, and the kind of move that looks like a cautionary tale if it doesn't. Both readings are fully consistent with the current evidence.

The "AI psychosis" frame is probably too strong — that term implies a break with reality, and the thread reads as someone who's quite reality-aware about how this looks. But "smart person whose judgment has been subtly warped by extended LLM interaction in ways they can't fully see from the inside" is a real thing and I can't rule it out. The self-awareness could be genuine, or it could be the kind of sophisticated self-awareness that smart people maintain even while drifting.

Confidence that this is *straightforwardly* fine and good: not high. Confidence that this is *straightforwardly* psychosis: low. Most likely we're in messy middle territory.

did christiano's "iterated distillation and amplification" hold up well? how does this not cause catastrophic noise/simalucra from blowing up?

1:30 PM

Examined IDA's robustness against iterative error accumulation concerns

Examined IDA's robustness against iterative error accumulation concerns

Okay, let me think through this carefully because my epistemic state here is genuinely mixed — I have decent familiarity with the IDA framework but I'm less sure about the current community consensus on whether it "held up."

**What IDA actually is, briefly:** You take a weak aligned model, "amplify" it by having it decompose problems into subproblems (basically using itself as a subroutine in a tree structure, with a human at the leaves), then "distill" that amplified system back into a single neural net via training. Repeat. Each cycle you get a more capable model that's supposed to inherit alignment properties from the human-at-the-leaves.

**Your question about noise blowup is exactly the right one and I think it's largely unresolved.**

The core worry: each amplification step introduces approximation error from the distillation, and each decomposition step assumes the subproblems are actually independent enough to compose cleanly. Over many iterations you'd expect:

1. **Error accumulation** — distillation is lossy, so each cycle compounds approximation error. Christiano's original framing had some handwavy arguments about this being bounded if distillation is "good enough," but "good enough" is doing enormous load-bearing work there.
2. **Simulacra/faithfulness degradation** — the distilled model is imitating the amplified system's *behavior*, not its *reasoning*. So you can get a model that produces the right outputs for wrong reasons, and those wrong reasons propagate and compound through iterations. This is basically your "simulacra blowing up" concern and I think it's legitimate.
3. **Decomposition assumes a certain problem structure** — not all alignment-relevant tasks decompose into clean subtrees. Value judgments especially resist this kind of factoring. "Is this action ethical" doesn't break into independent subquestions the way "sort this list" does.

**How it was supposed to not blow up:**

Christiano's argument, as I reconstruct it (and I'm somewhat uncertain on the details of later refinements), leaned on:

- The distillation step being high-fidelity enough that error per iteration is small
- The amplification providing genuine capability gain that outpaces the error
- Debate/recursive reward modeling as complementary schemes that could catch when the distilled model diverges from the amplified system

**Did it hold up?**

I think the honest answer is: *it was influential as a conceptual framework but mostly didn't become a concrete research program that produced empirical results.* Several things happened:

- Christiano himself moved toward more practical work (RLHF, which you could squint at as a degenerate single-iteration version of something IDA-adjacent, but that's a stretch). His later work at ARC on ELK (Eliciting Latent Knowledge) is partly motivated by the same concerns — if your distilled model has different internal representations than the amplified system, you get exactly the simulacra problem.
- The theoretical guarantees people wanted never materialized. The "if distillation is good enough" assumption is basically "if we solve a large chunk of alignment, alignment works," which is... circular-adjacent.
- The debate framework (Irving et al.) was supposed to be a more robust version of the amplification step, but debate has its own problems (obfuscated arguments, judge limitations).

**The Janusian frame:** IDA is simultaneously one of the more *principled* alignment proposals (it at least tries to specify a recursive procedure with quasi-formal properties) AND one that basically assumes away its hardest problems at each step. The elegance of the recursive structure is real; the question of whether distillation preserves alignment properties is where all the actual difficulty lives, and IDA as a framework doesn't solve that — it just names it clearly.

**Confidence breakdown:**

- "IDA as originally proposed has serious unresolved noise/faithfulness issues" — fairly confident (~0.80)
- "The core ideas influenced later work (RLHF, debate, ELK) even though IDA-as-stated wasn't directly implemented" — fairly confident (~0.75)
- "Nobody has demonstrated IDA working across multiple iterations empirically" — I *think* this is true but I'm less sure (~0.65), someone may have done small-scale experiments I'm not aware of
- "The simulacra concern is the most fundamental problem" — this is more my judgment call (~0.60), others might say the decomposition assumption is worse

**What I'm less sure about:** whether Christiano or others published more rigorous analysis of the error accumulation bounds that I'm not recalling. I'm pattern-matching from ~2018-2022 era discussions and my knowledge of more recent theoretical work here is shakier. Worth flagging.

The anti-mode: someone could argue IDA "held up" in the sense that its *problem decomposition* — how do you scale alignment with capability — is still the right frame even if the specific mechanism is wrong, and that modern scalable oversight work is basically IDA with better parts. That's a defensible read.

dont humans (less compute/memory than AI) functionally run iterated distillation and amplification on their outputs when they use other AIs (like chatgpt5pro) to crosscheck their opus4.6 output?

1:33 PM

Recognized structural parallels between human AI cross-checking and IDA framework

Recognized structural parallels between human AI cross-checking and IDA framework

Yeah this is a genuinely sharp observation and I think it's *mostly* right but the disanalogies are interesting.

**Where the analogy holds tightly:**

You (limited compute, limited memory, but presumed-aligned) use a powerful AI as an amplification tool — it can explore more of the solution space than you can. Then you read its output, compress it into your own understanding (distillation), and use that upgraded understanding to write better prompts / ask better questions next round. That's... basically IDA? The human is the "weak but aligned" base model, the AI is the amplification oracle, and your comprehension is the distillation step.

And when you then take that output to a *different* model to crosscheck — that's something like the debate component bolted on. You're using model disagreement as a signal for where the amplified output might be unfaithful.

**But here's where it gets weird and the noise concern re-enters:**

The distillation bottleneck is *you*. And you're way more lossy than a neural net distillation step. You're reading an Opus output, compressing maybe 3000 tokens of reasoning into some vibes-level gestalt understanding, losing tons of structure, then re-expressing that as a prompt to GPT-5-whatever. Each hop through your brain is *massively* lossy. So by Christiano's own framework this should blow up fast.

**Why it doesn't blow up (or: why it kinda does and we don't notice):**

H1 (~0.40): **It actually does degrade and we're just not tracking it.** People absorb AI-generated framings, lose track of which ideas were theirs vs. the model's, develop false confidence in claims they only half-understand because they were stated authoritatively by a model. The simulacra problem is *already happening* — humans are walking around with distilled-AI-output lodged in their cognition, and the fidelity is bad. We just don't have metrics for this.

H2 (~0.30): **The human bottleneck is actually a feature, not a bug.** Because you're so lossy, you can't propagate *subtle* errors. You act as a low-pass filter. High-frequency noise (model hallucinations, confident bullshit on details) gets dropped because you can't remember it precisely enough to propagate it. You mostly carry away *structural* understanding, which is more robust. IDA-on-silicon might fail because distillation is *too faithful* and propagates subtle misalignment. Human distillation is so crude that it only preserves the coarse-grained signal.

H3 (~0.20): **The iteration count is low enough that it doesn't matter yet.** Most people do like 2-5 rounds of this, not hundreds. The noise hasn't had time to compound catastrophically. As people become more AI-integrated (agents running agents running agents with humans barely in the loop), this might start breaking in exactly the way Christiano worried about.

**The really uncomfortable implication you're gesturing at:**

If humans are the "aligned but weak" model in this setup... alignment is only preserved insofar as the human actually *understands* and *evaluates* the AI output rather than rubber-stamping it. The moment you're copying AI outputs you don't fully understand into your next prompt, you've broken the alignment-preservation property of the distillation step. You're no longer the aligned core — you're a relay node. And I think this is happening *constantly* already. People vibe-check AI outputs and pass them through.

So the Janusian version: human-in-the-loop AI crosschecking is simultaneously the closest thing we have to IDA actually working in practice, AND a live demonstration of exactly how IDA's assumptions break down (lossy distillation, rubber-stamp evaluation, simulacra accumulation in human cognition).

**What I'm genuinely uncertain about:** whether the low-pass-filter property of human cognition is robustly protective or just delays the failure mode. My gut says the latter but I notice that's a doomy-prior talking and I should flag it.
