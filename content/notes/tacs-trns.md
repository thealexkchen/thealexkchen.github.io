# tACS/tRNS

Not quite. The brain’s rhythms do drift, and phase matters, but saying tACS “only works” closed-loop is too strong.

- **Open-loop can work** when you match the stimulation frequency to the endogenous rhythm and get enough field in the right place. You can shift alpha power and behavior with fixed-frequency, individualized tACS, and there’s even direct animal evidence of alpha entrainment without closed-loop. Effects are modest and state-dependent, but they’re real.
- **Closed-loop helps a lot** when the target oscillation is wobbly or when you need phase-specific effects. Locking stimulation to the ongoing phase boosts reliability and enables bidirectional control (enhance at one phase, suppress at the opposite). That’s been shown cleanly for tremor by phase-locking tACS to the tremor itself.
- **Phase really matters to physiology.** MEPs and steady-state responses vary with the phase at which the tACS cycle hits cortex. You can get enhancement at one phase, suppression at another, even with open-loop if the endogenous rhythm is stable enough during the block. Closed-loop just keeps you on target as phases drift.
- **Practical split:**
  - If your rhythm is stable or externally driven (e.g., steady-state sensory), open-loop with individualized frequency often suffices.
  - If your rhythm meanders (most cognition) or you need maximum effect size/precision, go closed-loop phase-locked tACS. Tooling exists to do fast phase tracking in real time.

So yes, ridges and troughs drift. Closed-loop lets you surf the wave; open-loop can still nudge the ocean if you pick the right frequency and montage. You don’t need a sniper rifle every time, but it’s handy when the target won’t sit still.

===

Short answer: not really. The “catch a trough and super-depolarize it” story fits phase-locked stimulation (tACS), not tRNS. tRNS is zero-mean, aperiodic noise, so it isn’t aligned to any particular phase of your ongoing oscillations. It helps mostly because noisy, fast fluctuations nudge a nonlinear, near-threshold system into firing more often and carrying weak signals better. That’s stochastic resonance and temporal summation, not trough hunting

What’s actually doing the work, in brief:

- **Stochastic resonance:** add the right amount of noise to a nonlinear system and subthreshold inputs cross threshold more often, improving detection and behavior. That’s been shown directly with tRNS over visual cortex. Too little noise does nothing; too much drowns the signal.
- **Sodium-channel kinetics:** pharmacology shows blocking voltage-gated Na⁺ channels blunts the excitability boost from tRNS, which points to rapid fluctuations biasing channel opening and making spikes easier to trigger. High-frequency tRNS (roughly 100–640 Hz) is the sweet spot for this.
- **State dependence, not phase dependence:** because the current is random, sometimes it lands on troughs, sometimes on peaks. The net facilitation comes from the system’s nonlinearity and proximity to threshold, not preferentially depolarizing troughs. Some papers see oscillatory changes (e.g., gamma), others don’t; there’s no consistent phase-specific story.
- **Lasting excitability changes:** brief HF-tRNS over M1 increases corticospinal excitability for ~60 minutes, which is robustly reported, again without any need to invoke trough timing.

So your intuition has the right spirit (timing matters in brainland), but with tRNS the win comes from noise helping a twitchy system do more with faint inputs, not from sniping troughs like a waveform ninja. If you want phase tricks, that’s tACS territory; tRNS is the chaos goblin that boosts SNR when dosed just right.

==

Not quite. The brain’s rhythms do drift, and phase matters, but saying tACS “only works” closed-loop is too strong.

- **Open-loop can work** when you match the stimulation frequency to the endogenous rhythm and get enough field in the right place. You can shift alpha power and behavior with fixed-frequency, individualized tACS, and there’s even direct animal evidence of alpha entrainment without closed-loop. Effects are modest and state-dependent, but they’re real.
- **Closed-loop helps a lot** when the target oscillation is wobbly or when you need phase-specific effects. Locking stimulation to the ongoing phase boosts reliability and enables bidirectional control (enhance at one phase, suppress at the opposite). That’s been shown cleanly for tremor by phase-locking tACS to the tremor itself.
- **Phase really matters to physiology.** MEPs and steady-state responses vary with the phase at which the tACS cycle hits cortex. You can get enhancement at one phase, suppression at another, even with open-loop if the endogenous rhythm is stable enough during the block. Closed-loop just keeps you on target as phases drift.
- **Practical split:**
  - If your rhythm is stable or externally driven (e.g., steady-state sensory), open-loop with individualized frequency often suffices.
  - If your rhythm meanders (most cognition) or you need maximum effect size/precision, go closed-loop phase-locked tACS. Tooling exists to do fast phase tracking in real time.

So yes, ridges and troughs drift. Closed-loop lets you surf the wave; open-loop can still nudge the ocean if you pick the right frequency and montage. You don’t need a sniper rifle every time, but it’s handy when the target won’t sit still.

==

Short version: right now, **tRNS wins** for ADHD. Closed-loop tACS is promising in theory, but the ADHD-specific data just isn’t there yet.

What we actually know

- **tRNS has RCTs in ADHD** (mostly kids) showing symptom improvements when paired with cognitive training. One 2-week, double-blind trial targeting rIFG + lDLPFC reduced ADHD-RS scores and shifted EEG markers of E/I balance; some sleep-onset delay showed up as a side effect.
- A separate experiment in kids found **on-task gains** in inhibition, working memory, and risk decision-making during tRNS (dlPFC + vmPFC). It was a single-session design, so it speaks to acute effects, not long-term change.
- Head-to-head in children, **tRNS outperformed tDCS** on clinical ratings and working memory after a week of sessions with training.
- **tACS in ADHD is thin and mixed**, and that’s without the closed-loop part. A recent crossover in adults trying to boost alpha didn’t beat sham on alpha power or attention.
- **Closed-loop tACS** has good mechanistic logic and successes in other domains (e.g., sleep slow-wave boosting, tremor), but **ADHD-specific closed-loop trials aren’t established** yet. Reviews argue it’s the next step, but that’s different from clinical evidence.
- Zooming out, meta-analyses of NIBS in ADHD say effects are **modest and state-dependent**, with protocols and targets mattering a lot.

Why tRNS likely does better today

- It doesn’t need to track your phase. ADHD circuits are noisy and near-threshold; **stochastic resonance** from HF-tRNS can help weak prefrontal signals get through, especially when you’re actively training the skill. That pairs neatly with cognitive training blocks in the positive studies.
- Closed-loop tACS needs reliable online phase estimation and artifact handling. That tooling exists in labs, but not in mainstream ADHD trials yet, so we don’t have outcome data to lean on.

If you’re deciding between them (practically)

- **Most evidence-based bet right now:** supervised **HF-tRNS + cognitive training**, prefrontal-focused, multi-session. That’s the combination that moved clinical scales.
- **Closed-loop tACS:** conceptually ideal for phase-specific control, but, for ADHD, it’s still a research play. If you’re going this route, do it inside a study with real-time EEG and defined behavioral endpoints.

Safety notes that actually matter

- tRNS in the pediatric RCT was generally well tolerated, but one signal was **longer sleep-onset latency** and more wake-ups in the active group. Plan sessions earlier in the day and monitor sleep if you’re in a study.

Bottom line

- For ADHD today: **tRNS > closed-loop tACS** on real evidence. If closed-loop tACS catches up with solid ADHD trials, the answer could flip. Until then, the boring choice backed by data is noise plus training, not phase-locked wizardry. If you want to track real options, keep an eye on registered tRNS/tACS ADHD trials recruiting now.
