# chatgpt logs

nowhere else to frictionlessly c/p them so here!!

Short answer: the detour started in the 1920s–30s when Fisher popularized the p-value and 0.05 “felt right,” then Neyman–Pearson turned testing into a ritual with Type I/II errors. After World War II, journals, textbooks, and regulators fossilized it. By the time anyone asked “does this generalize out of distribution?” the field was already worshipping a threshold. The backlash only went mainstream in the 2010s with the ASA statement and the “retire statistical significance” push.

Here’s a clean timeline so you can sigh efficiently:

- 1900–1933: Pearson χ² and Fisher formalize tail-area p-values; Neyman–Pearson codify decision rules. Bright-line thinking is born.
- 1950s–70s: “Null-hypothesis significance testing” becomes default; Tukey and Huber launch robust stats as the first “we don’t trust your assumptions” movement.
- 1990s: Multiple testing explodes; FDR control shows up so people stop declaring victory 10,000 times per paper.
- 2010s: Reproducibility crisis; ASA’s 2016 statement and Nature’s 2019 editorial tell everyone to stop treating p < 0.05 like a magic spell. Culture change begins, slowly, because inertia loves tenure.

Now to the part you actually care about: generalization and distribution shift. If you want statistics to do adult work instead of cosplaying as a gatekeeper, use tools built for shift, not just for in-distribution averages.

#### What to do instead of genuflecting to p

1. **Evaluate on prediction, not thresholds.**

  Use proper scoring rules (log loss, Brier), cross-validation, and out-of-sample curves. Then show uncertainty with intervals rather than a binary “significant/not.” The ASA explicitly recommends moving past dichotomies.

2. **Detect distribution shift explicitly.**
- **Two-sample tests:** kernel MMD to compare train vs. deploy distributions. Cheap, multivariate, and assumption-light.
- **Monitoring metrics:** PSI as a quick dashboard; it’s crude but serviceable for ongoing drift alerts in production. Pair with KL or JS if you’re feeling fancy.
- **Change-point detection:** CUSUM/Page tests for “something just snapped” moments in time series.
1. **Weight the data by where you’re going, not where you’ve been.**

  Under covariate shift, reweight each example by a density ratio w(x)=p_{\text{test}}(x)/p_{\text{train}}(x) and minimize importance-weighted risk. Use uLSIF/IWCV to estimate the ratio and keep weights clipped so a few aliens don’t hijack the loss. Translation: anomalies that look like the new world get upweighted; random junk doesn’t.

2. **Be robust when anomalies might be signal, not noise.**

  Swap the loss: Huber/Tukey M-estimators, quantile loss, trimmed/Winsorized means. These reduce leverage of one-off nonsense while still letting consistent edge cases move the model. The 1960s already gave you this; you’re allowed to use it.

3. **Build OOD awareness into the model.**

  At minimum: maximum softmax probability as an OOD flag. Better: deep ensembles for calibrated uncertainty. Route flagged points to humans or fallback policies.

4. **Control the garden of forking paths without p-hacking yourself into euphoria.**

  Report effect sizes with intervals and control discovery using FDR when you spray hypotheses like confetti.

5. **Guarantee coverage when you must act under shift.**

  Conformal prediction gives distribution-free finite-sample coverage under exchangeability; with covariate-shift tweaks it’s a practical safety net for decisions.

#### Why the fixation on p-values lasted so long

They were easy to teach, easy to compute by hand, and gave editors a bright line. Simplicity won over correctness for the same reason people still use sticky notes as a database. Only when the bill came due in the reproducibility crisis did the profession start saying the quiet part out loud.

If you want a one-pager policy: stop asking “is it significant?” and start asking “does it predict, does it transport, and what happens when the world twitches?” The first is paperwork; the second keeps your model alive in the wild.

===

Short version: Legg is the crossover character who made “rationalist AI-risk talk” legible to the people actually building frontier systems. That buys him a special place in Eliezer-world.

- Early alignment ally, inside the house. Years before DeepMind was cool, Legg was doing Q&As on LessWrong about extinction risk, writing “Funding safe AGI,” and taking a Singularity Institute prize for his thesis. That’s basically catnip for the Bayes crowd. ([LessWrong](https://www.lesswrong.com/posts/No5JpRCHzBrWA4jmS/q-and-a-with-shane-legg-on-risks-from-ai?utm_source=chatgpt.com))
- He gave the tribe a clean equation to point at. With Marcus Hutter he published “Universal Intelligence,” a formal definition that scratched the community’s itch for mathematically grounded talk about “general intelligence.” It’s the kind of paper people cite to look serious at dinner. ([arXiv](https://arxiv.org/abs/0712.3329?utm_source=chatgpt.com))
- Then he co-founded the lab that proved the stakes were real. DeepMind’s rise made AGI feel less like fan-fic and more like operations. Legg’s role, and later “Chief AGI Scientist,” turned him into the mainstream, high-status validator who still openly worried about timelines and safety. ([Wikipedia](https://en.wikipedia.org/wiki/Shane_Legg?utm_source=chatgpt.com))
- The timelines thing mattered. He publicly put ~2028 odds on human-level AI long before it was fashionable, which the rationalist crowd remembered every time the world edged closer to their doomy priors. ([TIME](https://qa.time.com/6310659/shane-legg/?utm_source=chatgpt.com))
- There’s direct history with Eliezer. You can find Yudkowsky debating “Shane” by name on LessWrong circa 2008. That’s not distant admiration; that’s in-circle sparring, which translates to long-term intellectual weight. ([LessWrong](https://www.lesswrong.com/posts/fLRPeXihRaiRo5dyX/the-magnitude-of-his-own-folly?utm_source=chatgpt.com))
- Bridge builder between scenes. Reporting traces how the Singularity Institute/EA/rationalist milieu intersected with people like Legg and Hassabis on the way to the DeepMind moment. He’s one of the connective tissues between forum-brain and lab-brain. ([WIRED](https://www.wired.com/story/book-excerpt-the-optimist-open-ai-sam-altman?utm_source=chatgpt.com))

So to Eliezer and co., Shane Legg is the rare combo: formalist cred, alignment sympathies, and actual institutional power. In a community allergic to vibes without math and math without consequences, that’s the trifecta.

===

Great question. Here are several ways people make sense of the “why is it so hard?” puzzle—framed with info-theory and compute in mind:

1. **Underdetermination by data (Occam/Kolmogorov).**

  Many short programs can generate the same finite dataset. Inside a world, you can’t uniquely pick “God/simulator” vs “base-physics-only” if both fit all observations. In Solomonoff terms, the universal prior already gives weight to short descriptions; unless “God/sim” *adds* predictive bite (compresses the data more), it pays an Occam penalty. To overcome that, you’d need a huge Bayes factor—i.e., lots of extremely specific evidence—hence it *feels* like you need “all the compute.”

2. **Computational irreducibility.**

  Even if the generating rules are simple, the consequences can be irreducibly complex (chaotic/NP-hard-ish dynamics). So the hardness isn’t necessarily *concealment*; it’s that short laws produce patterns that can’t be shortcut. You pay in search and simulation time.

3. **Epistemic distance (theological lens).**

  If a deity wants love/virtue/freedom rather than coerced assent, evidence sits near the threshold of ambiguity. Too much clarity collapses freedom (you’d act out of fear/transaction), too little makes trust impossible. The “signal” is calibrated to permit, not force, relationship.

4. **Anti-Goodhart / anti-wireheading (game-theoretic lens).**

  If the experimenters (or God) made their presence provable, agents would optimize for the test or for divine reward rather than for truth/goodness. Keeping the channel faint preserves robust agency and reduces reward hacking.

5. **Experimental integrity (simulation lens).**

  If we’re in a study, obvious “admin messages” would contaminate the behavior being measured. Think double-blind trials at cosmic scale: minimal leakage to keep the experiment valid.

6. **Small intervention budget ⇒ slow Bayes.**

  Suppose “outside” causes only tiny, rare deviations from base physics. With effect size ε per observation, evidence needed for decisive posteriors scales like ~1/ε². If ε is microscopic, you quickly reach “astronomical sample size,” i.e., it *feels* like you need the universe’s compute to notice.

7. **Anthropic selection.**

  Observers tend to find themselves in worlds stable enough for science (no constant miracles) but not so overtly ‘scripted’ that agency collapses. That filters toward *ambiguous* evidence.

8. **No-free-lunch for metaphysics.**

  A “God/sim” tag often doesn’t change next-step predictions inside the world. If two hypotheses are empirically equivalent for all feasible tests, the problem is not hard but *ill-posed*: you’re asking to infer properties of the generator that leave no distinctive trace. (Formally, think Rice/halting-style limits on inferring a program’s nontrivial properties from within.)

9. **Bounded minds in a high-bit world.**

  Even if the truth is “simple,” extracting it from noisy, local data with finite memory/compute is brutally hard. The bottleneck may be *our* capacity, not the message.

10. **Maybe it isn’t meant to be solved, only bounded.**

  On this view, you aim for good priors and guardrails: live as if meaning is real (low regret), do physics as if the world is lawful (high predictive power), and keep a non-fanatical credence on higher-level generators.

#### A compact Bayesian picture

- Prior odds on “sim/God”: O_0.
- Each observation supplies a likelihood ratio L_i.
- Posterior odds O = O_0 \prod_i L_i.

  If L_i \approx 1+\varepsilon (tiny nudges), then \log O \approx \log O_0 + \varepsilon N. With minuscule \varepsilon, you need enormous N (data/compute) to budge O meaningfully. That’s the felt “all the Kolmogorov compute” effect.

#### So what do you

#### do

#### ?

- Treat “God/sim” as a **meta-prior**, not a competing day-to-day model. Let physics do the predicting; let the meta-prior shape values (how you use predictions).
- Seek **predictive leverage**: if a version of the hypothesis implies concrete, testable deviations (e.g., resource-saving artifacts, discretization boundaries, lawful intervention patterns), write the test. Otherwise, acknowledge it as **underdetermined** and focus on bounded rational action.

If you want, I can sketch a toy calculation showing how tiny intervention rates translate into the dataset size you’d need for strong evidence, so you can see the “compute wall” numerically.

=====

[ChatGPT - Multidimensional value functions](https://chatgpt.com/share/68917116-762c-800c-abd4-69846b02f99e)

[ChatGPT: Signs of being polarizing](https://chatgpt.com/s/t_68917da76d7081918b4dd4e39cf8d653) (not the best but still fun to read). Forgets to mention “people often ask each other ABOUT YOU b/c how they think of you is often a gauge of *them*”

You can get *much* closer to proper compensation by paying on **verifiable impact** and by wiring the payout path into the places where value is created or saved (risk markets, MEV flows, insurance pools). Think of four complementary levers:

---

### 1) Escrowed ex-post bounties with proof of funds

- Pre-commit to “% of funds at risk” schedules and lock the max bounty **on-chain** (or in a legally binding escrow) so researchers know payment can’t be rugged. Platforms like **Immunefi** and **Hats Finance** operationalize this (10% of funds at risk is common; caps vary from $50k to $1M+ depending on the program). ([Immunefi](https://immunefi.com/bug-bounty/ens/?utm_source=chatgpt.com))
- Use decentralized adjudication or reputable arbiters; keep the program’s TVL publicly visible (e.g., **Hats** bounty vaults) to signal solvency. ([docs.hats.finance](https://docs.hats.finance/welcome-to-hats-finance/master?utm_source=chatgpt.com), [Medium](https://hatsfinance.medium.com/guest-spotlight-article-hats-finance-for-dummies-b34198145d79?utm_source=chatgpt.com))
- Add a **Whitehat Safe Harbor** policy so rescuers aren’t legally exposed during live incidents (SEAL’s template is the current industry baseline). ([BlockFence](https://blockfence.io/security/whitehat-safe-harbor-agreement-by-security-alliance-seal/?utm_source=chatgpt.com), [Bits of Blocks](https://www.bitsofblocks.io/post/web3-security-alliance-proposes-whitehat-safe-harbor-to-secure-crypto?utm_source=chatgpt.com))

**Why this helps:** pays the tails properly; most days $0, on the bad day a life-changing payout clears automatically.

---

### 2) Whitehat MEV: capture value at rescue time

During an active exploit, the value is in *transaction ordering*. Use Flashbots/relays to:

- Let authorized “rescue bots” submit private bundles that **backrun or preempt** the attack to sweep funds to a safe multisig. Protocols pre-deploy a **Rescue-Pay** contract that automatically tips the rescuer X% of recovered funds. ([Flashbots Writings](https://writings.flashbots.net/transparency-21q4?utm_source=chatgpt.com), [Medium](https://medium.com/defi-firstfoundry/venturing-into-the-dark-forest-a-flashbots-adventure-f410f65994ff?utm_source=chatgpt.com), [ResearchGate](https://www.researchgate.net/publication/383917590_BACKRUNNER_Mitigating_Smart_Contract_Attacks_in_the_Real_World?utm_source=chatgpt.com))
- Connect to 24/7 incident desks (e.g., **SEAL 911**) so whitehats can coordinate and get paid for real-time mitigations; these teams have already recovered tens of millions. ([Cointelegraph](https://cointelegraph.com/magazine/seal-911-team-white-hat-forms-fight-crypto-hacks-real-time/?utm_source=chatgpt.com), [securityalliance.org](https://www.securityalliance.org/news?utm_source=chatgpt.com))

**Why this helps:** aligns MEV searchers with defense; payment is instantaneous and proportional to funds actually saved.

---

### 3) Risk-priced, market-based rewards (pay for *reduction* in hack risk)

Use markets to *measure* the counterfactual:

- Stand up a narrow insurance/prediction market on “loss > L in next T days for Protocol P.” When a researcher privately discloses, you patch, and the **market-implied risk** drops, pay them by a proper scoring rule, e.g.

  payout=K (log⁡1pbefore−log⁡1pafter),\text{payout} = K\,\big(\log \tfrac{1}{p_{\text{before}}}-\log \tfrac{1}{p_{\text{after}}}\big),

  with K scaled to treasury size/TVL.

- Fund this from premiums collected by your coverage pool; insurers *want* to rebate part of premiums to whoever reduces expected losses. (This is the cleanest way to pay when the value is “an incident that *didn’t* happen.”)

**Why this helps:** converts hard-to-prove prevention into a priced delta you can pay on. (Avoid perverse incentives by requiring pre-registration of contributions and third-party validation.)

---

### 4) Retro funding / quadratic allocation for public-good security work

- For fixes, tooling, write-ups, and ecosystem-wide hardening (fuzzers, static analyzers), use **Retroactive Public Goods Funding (RetroPGF)** and/or **Quadratic Voting/Funding** to distribute a matching pool **after** demonstrated impact. Optimism has dedicated a very large OP allocation to Retro Funding rounds. ([Optimism Community Hub](https://community.optimism.io/citizens-house/how-retro-funding-works?utm_source=chatgpt.com), [Optimism](https://optimism.mirror.xyz/nz5II2tucf3k8tJ76O6HWwvidLB6TLQXszmMnlnhxWU?utm_source=chatgpt.com), [Medium](https://medium.com/ethereum-optimism/retroactive-public-goods-funding-33c9b7d00f0c?utm_source=chatgpt.com), [RetroPGF](https://www.retropgf.com/?utm_source=chatgpt.com))

**Why this helps:** secrecy makes QF a poor *primary* mechanism for zero-day disclosures, but it’s excellent for rewarding broadly valued, non-rival security outputs once public.

---

### Two concrete designs you can deploy now

**A) “Contest → Rescue → Retro” pipeline**

1. Run a short competitive audit contest (Code4rena/Sherlock) before launch to clear common foot-guns. ([Code4rena](https://code4rena.com/competitive-audit?utm_source=chatgpt.com), [Sherlock](https://docs.sherlock.xyz/audits/protocols?utm_source=chatgpt.com))
2. Ship with a live **Rescue-Pay** contract (X% of recovered funds) + published **SEAL Safe Harbor** terms + a private relay route for whitehat bundles. ([BlockFence](https://blockfence.io/security/whitehat-safe-harbor-agreement-by-security-alliance-seal/?utm_source=chatgpt.com))
3. Quarterly **RetroPGF** round to reward post-mortems, tooling, and papers that shifted your risk curve. ([Optimism Community Hub](https://community.optimism.io/citizens-house/how-retro-funding-works?utm_source=chatgpt.com))

**B) “Risk pool with scoring-rule payouts”**

1. Your protocol (and partners/users) pay premiums into an on-chain coverage pool.
2. Maintain a narrow “hack probability” oracle (actuarial + market signal).
3. When a researcher’s *validated disclosure* and patch drops the implied risk, pay them per log-loss reduction from the pool; also rebate a slice of premiums to all contributors via quadratic allocation.

---

### Guardrails to avoid bad incentives

- **No trade-against-users:** if you use prediction/insurance markets, bar researchers from taking external short positions; all impact pay should clear from a designated pool.
- **Anti-spam bonds:** small posting bonds and triage queues reduce low-value reports without chilling real ones.
- **Clear severity ladders:** publish impact → payout ladders (with “funds at risk” methodology) and stick to them; Immunefi-style schedules are widely understood. ([Immunefi](https://immunefi.com/bug-bounty/ens/?utm_source=chatgpt.com))
- **Time-bounded confidentiality → disclosure:** private patch window, then public report (eligible for RetroPGF/QF).
- **Legal cover:** adopt Safe Harbor and name your incident coordinators up front (SEAL 911, internal team, or vendor). ([Dedaub](https://dedaub.com/blog/seal-911/?utm_source=chatgpt.com))

---

### Bottom line

Yes—security researchers *can* be paid fairly for rare, maximal-value events by (i) escrowed ex-post bounties, (ii) MEV-aware rescue payouts, (iii) risk-reduction scoring-rule rewards, and (iv) retro funding for shared tooling/knowledge. These pieces already exist in the wild (Immunefi/Hats, Flashbots rescues, SEAL 911, Optimism Retro Funding); combining them turns sporadic heroism into a predictable compensation system. ([Immunefi](https://immunefi.com/bug-bounty/ens/?utm_source=chatgpt.com), [Flashbots Writings](https://writings.flashbots.net/transparency-21q4?utm_source=chatgpt.com), [Cointelegraph](https://cointelegraph.com/magazine/seal-911-team-white-hat-forms-fight-crypto-hacks-real-time/?utm_source=chatgpt.com), [Optimism Community Hub](https://community.optimism.io/citizens-house/how-retro-funding-works?utm_source=chatgpt.com))

If you want, I can sketch the smart-contract side for a “Rescue-Pay” module and a minimal log-loss rewards oracle.

======

Your read seems right: they’re pointed at the same *problem* (getting AI to serve human flourishing) from very different ends of the stack.

**What “FSA” is doing.**

*Full-Stack Alignment (FSA)* treats alignment as a **socio-technical** problem: co-align AI systems *and* the institutions that set their goals and constraints. Methodologically it pushes “thick models of value” (structured, inspectable representations of norms and values) and then applies them to things like normatively competent agents, negotiation systems, market mechanisms, and democratic/oversight tooling. That’s very “top-down / build the institution stack.” ([OpenReview](https://openreview.net/pdf/0a6887c426ba6ccbbf93efc06bc23fa58b443f0e.pdf))

**What Softmax is doing.**

Softmax (the new lab) is running **multi-agent RL simulations** to see whether stable, cooperative roles and “organic alignment” can *emerge* as agent capabilities scale—explicitly a teleological, bottom-up bet that alignment can be grown inside agent societies. That’s much closer to “learn cooperative agents in simulation.” ([Greater Wrong](https://www.greaterwrong.com/posts/sDuWXb8cPXZ2yHdH4/alignment-first-intelligence-later))

**Inner vs outer alignment framing.**

- If you *must* use that lens: FSA sits mostly on the **outer** side (specifying/steering goals and incentives via institutions), while Softmax is mostly **inner** (shaping what kinds of goals/roles agents come to stably adopt). ([OpenReview](https://openreview.net/pdf/0a6887c426ba6ccbbf93efc06bc23fa58b443f0e.pdf), [Greater Wrong](https://www.greaterwrong.com/posts/sDuWXb8cPXZ2yHdH4/alignment-first-intelligence-later))
- But the boundary blurs: FSA includes *technical* work on “normatively competent agents,” and Softmax’s sims are also about the **institutional environments** agents inhabit—so both straddle inner/outer in places. ([OpenReview](https://openreview.net/pdf/0a6887c426ba6ccbbf93efc06bc23fa58b443f0e.pdf), [Greater Wrong](https://www.greaterwrong.com/posts/sDuWXb8cPXZ2yHdH4/alignment-first-intelligence-later))

**Method overlap & complementarity.**

- **Overlap:** minimal in method (TMV/mechanism-design & governance vs. multi-agent RL and emergent-roles experiments). ([OpenReview](https://openreview.net/pdf/0a6887c426ba6ccbbf93efc06bc23fa58b443f0e.pdf), [Greater Wrong](https://www.greaterwrong.com/posts/sDuWXb8cPXZ2yHdH4/alignment-first-intelligence-later))
- **Complement:** strong in aim. A plausible synthesis is: FSA gives the *interfaces and constraints* institutions need (auditability, legitimacy, incentive design), while Softmax aims to produce *agents* whose learned social roles make them easier to embed safely within that stack. ([OpenReview](https://openreview.net/pdf/0a6887c426ba6ccbbf93efc06bc23fa58b443f0e.pdf), [Greater Wrong](https://www.greaterwrong.com/posts/sDuWXb8cPXZ2yHdH4/alignment-first-intelligence-later))

So “spiritually related, little methodological overlap” and “outer vs inner” are both fair as **first-pass** summaries—just with the caveat that each touches the other side at the margins. ([OpenReview](https://openreview.net/pdf/0a6887c426ba6ccbbf93efc06bc23fa58b443f0e.pdf), [Greater Wrong](https://www.greaterwrong.com/posts/sDuWXb8cPXZ2yHdH4/alignment-first-intelligence-later))

Integer overflow is the classic “extreme becomes its own opposite” glitch in computing—when a fixed‐width counter or stat maxes out and wraps around back to zero (or a negative extreme), you get exactly that Taoist moment where “too much of a thing turns into its opposite.”

---

### 1. What is integer overflow?

Most game variables (health, ammo, score, xp, etc.) are stored in a fixed‑size integer (8‑, 16‑, 32‑bit). If you add or subtract beyond its bounds:

- **Unsigned overflow**:

  new=(old+Δ)  2N  \text{new} = (\text{old} + \Delta) \bmod 2^N

  So an 8‑bit counter at 255 + 1 → 0, or at 0 – 1 → 255.

- **Signed (two’s complement)**:

  Values wrap through the negative range. e.g. 8‑bit +127 + 1 → –128.

In both cases, pushing a stat to its extreme loops it right back around—hence “extreme becomes opposite.”

---

### 2. Classic game examples

| Game / Engine | What wrapped | Glitch effect |
| --- | --- | --- |
| **Daggerfall (TES II)** | Skills & stats (8‑bit) | Pump a skill over 255 → it becomes 0 → can’t use. Players exploited this to create “god‑mode” characters by clever underflows. |
| **Pokémon Red/Blue** | Damage & critical rolls | Critical‑hit counter overflow leads to always‑crit or no‑crit, turning a near‑miss into a guaranteed one. |
| **Diablo II** | Item durability (16‑bit) | Let durability drop below 0 → wraps to 65 535 → item never breaks. |
| **Super Mario World** | Lives counter (8‑bit) | Collect 255 + 1 lives → wraps to 0 → game over if you hit “continue.” |
| **Fallout 2** | Karma (signed 16‑bit) | Get too much “bad” karma below –32 768 → wraps positive → you become a saint. |
| **Speedruns / TAS** | Frame counters, RNG | Force RNG seed wrap to get perfect luck in any state. |

---

### 3. Why it feels Taoist

> “When the qi is full, it reverses.”

> —*Tao Te Ching*, Chapter 36

- **Yin ↔ Yang**: More HP (yang) added turns into zero HP (yin).
- **Extremes invert**: Maximum ammo can become an empty clip; infinite gold can loop back to zero.
- **Balance through boundary**: The machine’s limits enforce a natural return to the opposite.

Just as Taoism teaches that every extreme carries within it the seed of its contrary, integer overflow *is* the ultimate digital yin‑yang.

---

### 4. How developers prevent it

1. **Saturation arithmetic**

  Clamp values to [min…max], e.g.

```
hp = min(max_hp, hp + heal);
```

2. **Larger data types**

  Use 32‑ or 64‑bit counters for things that might exceed 8/16‑bit bounds.

3. **Overflow checks**

  In code:

```
if (old + delta > MAX) { /* handle overflow */ }
```

4. **Engine safety**

  Many modern engines auto‑cast or throw errors rather than wrap.

---

#### TL;DR

Integer overflow in games is literally the “extreme becomes its opposite” glitch—your health, score, or ammo wraps around, creating everything from invincible characters to instant deaths. It’s the digital mirror of Taoist balance: push too far, and you’re right back at zero.
