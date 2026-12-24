# Dopamine

## Dopamine: signaling, timing and oxidative fate

> The useful distinction is between dopamine as a temporally and spatially varying neural signal and dopamine as a chemically reactive catechol. Increasing receptor signaling does not necessarily increase cytosolic oxidative products in a predictable ratio. The two questions require different measurements.

### 1. Neural gating: what is supported?

- **Basal ganglia:** dopamine modulates direct and indirect striatal pathways, but they are not simply mutually exclusive GO and STOP switches. Both populations can be activated around the same action, as shown in mice by [Cui et al.](https://www.nature.com/articles/nature11846). Action selection, competing alternatives, movement vigor and motor execution should be separated.
- **Prefrontal cortex:** D1 stimulation can sharpen working-memory tuning at moderate receptor activation and suppress it at higher activation. [Vijayraghavan et al.](https://pubmed.ncbi.nlm.nih.gov/17277774/) demonstrated this in behaving monkeys. An inverted U for a specified receptor/circuit/task is not a universal curve of all dopamine and cognition.
- **Timing:** distinguish perceived duration, response-time variability, decision threshold, motor latency and reward expectation. In [Soares et al.](https://pubmed.ncbi.nlm.nih.gov/27940870/), activation of midbrain dopamine neurons transiently slowed temporal estimates and inhibition sped them up in a mouse discrimination task. This directly contradicts the original notebook's blanket claim that more dopamine always speeds an internal clock.
- **Tonic vs phasic:** baseline concentrations, transients, clearance, terminal release and receptor occupancy need not co-vary. High tonic dopamine can alter dynamic range, but it does not imply that all activity becomes noisier or that jitter is a reliable dopamine biomarker.

### 2. How to investigate timing rather than assume a mechanism

| Rival explanation | Discriminating measurement |
| --- | --- |
| Sensory evidence or temporal encoding is noisier | Psychometric precision across interval lengths; stimulus-locked timing accuracy |
| Decision threshold changes | Joint accuracy/RT distributions and speed–accuracy manipulation |
| Motor initiation or execution varies | Response-locked EEG/EMG; movement-onset versus button-press latency; externally paced control |
| Previous-stimulus persistence or gating | Sequential trial effects; temporal generalization across task phases |
| Oscillatory phase changes response likelihood | Prestimulus phase/power prediction with controls for eye/muscle artifacts, time-on-task and multiple comparisons |

These are hypotheses and measurement choices, not a way to infer dopamine levels from EEG or subjective movement alone. See [neural oscillators](https://www.alexkchen.com/2a963368162580f9a087e6c951d136e4) for the distinction between rhythmicity, gain and stability.

### 3. The separate chemistry problem: retain signaling, reduce reactive metabolites

The [Dopamine Detox project and evidence map](https://inquilinekea.github.io/dopamine-redox-chemistry/) explores an NQO1-independent screening strategy for situations where quinone reduction is impaired. Its question is not how to lower dopamine generally; it is whether a reactive metabolite can be diverted without sacrificing the useful neurotransmitter.

- Dopamine oxidizes to dopamine-o-quinone, which can undergo ring closure and further oxidation to aminochrome. NQO1-mediated two-electron aminochrome reduction yields leukoaminochrome using reduced enzyme-bound FAD. One-electron reduction accesses a distinct cyclic semiquinone.
- GSTM2/glutathione conjugation is a known-product comparator. An adduct may still undergo oxidation; the project explicitly distinguishes capture from durable detoxification.
- MAO-mediated dopamine conversion to DOPAL opens a separate aldehyde-clearance branch; ALDH oxidizes DOPAL to DOPAC.
- Oxidized dopamine has been implicated in mitochondrial/lysosomal dysfunction and alpha-synuclein accumulation in human patient-derived dopamine-neuron models [Burbulla et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6021018/). This is not evidence that replacing NQO1 prevents disease in humans.

[Redox ladder](https://inquilinekea.github.io/dopamine-redox-chemistry/redox-ladder.html) · [Start here](https://inquilinekea.github.io/dopamine-redox-chemistry/start-here.html) · [Mechanistic background and canonical review](https://doi.org/10.1111/jnc.12686).

**Research decision:** distinguish chemical product identity, downstream oxidation/adduct burden, cellular survival and preservation of dopamine signaling. Endpoint DFT electronic energy is not a rate constant, free energy or clinical outcome.

---

### Original exploratory AI dialogue (retained for provenance)

The following older answer is not a validated account of dopamine physiology; use the corrected distinctions above, especially for direct/indirect pathway coactivation and the direction of timing effects.

Because dopamine isn’t “more = better.” It’s a gain control / gating chemical. Turn the gain up too high and the system starts firing off half-cooked decisions like a group chat at 2 a.m.
Here’s the clean neuro story for jumpy or inconsistent timing (and why it can show up as jumpy, inconsistent movement too).
\1) Dopamine pushes the basal ganglia toward “GO” too easily
In the basal ganglia, you’ve basically got:
a Go pathway (often simplified as D1-favored) that helps initiate actions/sequences
a No-Go pathway (often simplified as D2-favored) that helps suppress competing actions

Higher dopamine tends to bias selection toward Go and reduce braking. If it’s too high (or too noisy), the threshold for “initiate” drops.
Result: premature starts, extra micro-corrections, more switching, less stable pacing.
That’s the “jumpy” part: the system keeps saying “NOW” before it’s fully settled on what “now” means.
\2) Too much dopamine can reduce signal-to-noise (especially if it’s tonic)
There’s phasic dopamine (brief bursts: “important event / prediction error!”) and tonic dopamine (baseline level).
If tonic dopamine is too high:
receptors and downstream circuits can get closer to saturation
phasic changes become less informative relative to the baseline
neural activity can become more variable because the network is operating in a high-gain regime

Result: timing feels less consistent, because the internal “when” signal jitters.
\3) Inverted-U: optimal dopamine exists, and it’s not at the top
A lot of dopamine-dependent functions follow an inverted-U:
too low → sluggish initiation, slow internal pacing
optimal → stable timing, good gating
too high → impulsive gating + noisier control

So “too much” can make you fast-but-wrong, then constantly correcting, which looks like variability.
\4) The internal clock can speed up (and get messier)
In classic timing models (pacemaker/accumulator style), dopamine tends to speed the internal clock (more “ticks” per second). That means:
intervals can feel longer than they are
you may respond too early (like you swear it’s been long enough)
if dopamine is also noisy, the tick rate varies, producing inconsistent estimates

Result: jumpy timing and variable rhythm.
\5) Movement example: why running can look “jittery”
Running is a rhythmic motor program, but it still needs continuous gating and error correction:
basal ganglia help select and maintain the motor pattern
dopamine affects how easily you switch patterns or make corrections

Too much dopamine biasing “Go” can produce:
over-correction (tiny unnecessary adjustments)
inconsistent stride timing
trouble holding a steady cadence unless externally paced

(And yes, cerebellum and sensory feedback also matter, but dopamine can absolutely make the whole thing feel twitchy.)
The punchline
High dopamine (or unstable dopamine signaling) can make the basal ganglia:
trigger actions too readily
switch too easily
encode timing with more variability
turn “smooth prediction” into “impulsive guesses + corrections”

So you get jumpy timing: not just “faster,” but less stable.
If you want a very practical mental model: dopamine is the “commit” button. Too little and you can’t press it. Too much and you press it 12 times, then undo half of it.
