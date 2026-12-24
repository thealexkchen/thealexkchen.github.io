# neural oscillators

## From oscillation to instability: separate dynamical mechanisms

> A cell that is easy to excite, a synchronized population, a noisy switching system and a seizure are different dynamical objects. A plausible mechanistic model has to connect them by calibrated parameters and observable predictions, not by assigning a gene an unvalidated direction on a single gain dial.

### Distinguish the model levels

| Level | Useful model | What must be measured |
| --- | --- | --- |
| Single cell | Izhikevich or conductance-based model | Rheobase, firing-rate vs current curve, spike threshold, after-hyperpolarization, adaptation, response to synaptic conductance |
| Local population | Wilson–Cowan E/I mass | E/I transfer-function slopes, coupling, delays, relaxation and oscillation frequency |
| Network phases | Kuramoto/reduced phase oscillators | Natural frequencies, phase response curves, coupling geometry and phase locking |
| Noise-assisted detection | Threshold or bistable stochastic resonance | Hits vs false alarms, mutual information, spectral SNR, escape time |
| Task signals | EEG/MEG and behavioral state-space models | Trial-to-trial timing, baseline state, phase/power, phase-locked versus induced response |

### One mathematical diagnostic that improves the original answer

For the simplified E/I mass in the original note, linearize at a fixed point with local gains g_E and g_I:

```math
J=\begin{pmatrix}
(-1+g_Ew_{EE})/\tau_E & -g_Ew_{EI}/\tau_E\\
g_Iw_{IE}/\tau_I & (-1-g_Iw_{II})/\tau_I
\end{pmatrix}.
```

A stable two-dimensional fixed point requires tr(J) < 0 and det(J) > 0. A candidate Hopf crossing requires tr(J) = 0, det(J) > 0 plus transversality/nondegeneracy. The linear oscillation frequency at the crossing is sqrt(det J)/(2π). Increasing excitatory drive can change the fixed point and both gains, so it does not automatically create a Hopf transition. An ordinary Wilson–Cowan model also does not automatically include depolarization block; that needs additional biophysical dynamics. [Wilson & Cowan](https://pmc.ncbi.nlm.nih.gov/articles/PMC1484078/).

The same care applies to the Izhikevich model: a controls recovery timescale, b sensitivity of recovery to voltage, c voltage reset and d post-spike recovery increment. These are phenomenological parameters, not direct molecular concentrations. An ion-channel change may alter several parameters differently in different cell types. [Izhikevich's original model](https://doi.org/10.1109/TNN.2003.820440).

### Connect to the interactive noise experiments

[Stochastic Resonance & Kosko Adaptive Noise Lab (v2)](https://stochastic-resonance-lab.cloud.run/) implements controlled threshold examples and exploratory dynamic plants. Its simplest validated Gaussian benchmark uses equally likely ±0.75 signals, threshold 1 and zero-mean noise: information peaks around SD 0.664 at 0.1892 bits. At a bias of 1, zero noise yields 1 bit and noise becomes detrimental. That is stochastic detection—not proof that increased endogenous EEG noise improves cognition. The nonlinear double-well component needs timestep/seed, readout and clipping sensitivity checks. [Gammaitoni et al.](https://doi.org/10.1103/RevModPhys.70.223).

The analogous research question for real electrophysiology is whether a perturbation changes the transfer function, noise distribution, phase response or state occupancy. Compare matched stimulus/response conditions rather than treating increased phase locking as universally beneficial or pathological.

### A practical analysis sequence

1. Separate evoked (phase-locked) from induced time–frequency power; check baseline, muscle/eye artifact and trial counts.
2. Test prestimulus alpha/theta phase and power against RT **and accuracy**, with held-out trials.
3. Compare stimulus-locked and response-locked temporal generalization to distinguish encoding from preparation and motor onset.
4. For network synchrony, compare phase alignment, frequency dispersion, connectivity and directionality separately; control volume conduction and common reference.
5. Test whether a change in autocorrelation is predicted by a specified local eigenvalue approaching zero rather than by changing exogenous inputs, nonstationarity or a mixture of states.

Critical slowing, frequency/amplitude changes and synchrony are not universal seizure signatures; seizure onset/offset can involve different bifurcations and multistability. [Jirsa et al.](https://pubmed.ncbi.nlm.nih.gov/24919973/). Genetic predictions, without measured conductance or cell-type-specific functional evidence, cannot determine distance from a bifurcation.

Related: [Dopamine](https://www.alexkchen.com/2ef633681625803391d8f624719213b2) · [Collective rules: fractons, frustration and exotic phases](https://inquilinekea.github.io/alex-k-chen/collective-physics.html).

---

### Original exploratory AI dialogue (retained)

The original gene-to-parameter mappings below are qualitative conjectures. Its seizure and synchronization claims are not diagnostic or individually validated.

You’re basically asking: if the cortex is a pile of coupled oscillators, which knobs get nudged when genes push the system toward “twitchy” (seizure-prone) and “moody” (cycle-prone)? Short answer: the knobs that raise gain, slow recovery, and increase synchrony.

### 1) Single-cell: Izhikevich-style neuron

I’ll assume you meant the Izhikevich model:

\dot v = 0.04v^2+5v+140 - u + I,\quad
\dot u = a(bv-u),\quad
\text{if } v\ge 30\text{ mV, then } v\leftarrow c,\; u\leftarrow u+d.

Instability shows up as parameter shifts that make spikes cheaper and recovery weaker:

- **↑I (drive) or less negative c (reset)** → easier re-spiking, lower rheobase. Think persistent Na or Cav1.2 up, M-current down.
- **↓a (slower recovery) and/or ↓d (smaller after-spike kick to u)** → weaker adaptation, more tendency to tonic spiking/bursting. Epileptiform patterns emerge as the system approaches Hopf/SNIC thresholds.
- **↑b (stronger v→u coupling)** can generate low-threshold spiking and subthreshold oscillations; depending on operating point it promotes rhythmicity.

Translation: channelopathies and GABA deficits tilt these four dials toward “faster to fire, slower to settle,” which is what neurons do when they’re auditioning for a seizure.

### 2) Cortical column: Wilson–Cowan / neural-mass

For an E/I mass model

\tau_E \dot E = -E + F(w_{EE}E - w_{EI}I + P_E),\quad
\tau_I \dot I = -I + F(w_{IE}E - w_{II}I + P_I),

instability is a classic loop-gain story:

- **↑wEE, ↓wEI, ↓wII, ↑P_E, steeper F’** push the fixed point through a **Hopf bifurcation** into oscillations; keep pushing and you get larger, slower, spike-wave–like cycles and eventually depolarization block regimes.
- **τE/τI mismatch** shifts frequency bands (gamma→beta/theta) and widens the oscillatory region. Many seizure models are literally “move parameters until the Hopf line is crossed.”
- JR/Jansen–Rit columns show the same: low input or high gain give paroxysmal rhythms; coupling columns strengthens path to hypersynchrony.

### 3) Network view: Kuramoto-style synchrony

Treat each local circuit as an oscillator with natural frequency ωᵢ and coupling K:

\dot\theta_i=\omega_i+\frac{K}{N}\sum_j\sin(\theta_j-\theta_i)+\text{noise}.

- Instability = **↑K** or **narrower frequency dispersion g(ω)**, which boosts the **order parameter r** toward 1 (global phase-lock). Seizure is the vulgar, maximalist version of this. Noise D modulates how abruptly r rises.

### 4) How gene hits map to these knobs (phenomenology)

- **CACNA1C↑, SCN2A gain, KCNQ2/3 loss** → ↑I, less negative c, ↓a/↓d effective adaptation. Net: higher intrinsic gain and slower recovery. In mass models that looks like ↑wEE and steeper F’. In Kuramoto, effective ↑K and higher r.
- **GABA-A/B deficits (GABRB2/GABBR2)** → ↓wEI and ↓wII, raising loop gain and widening the Hopf region; network synchronizes more easily. In phase language, inhibition sets the brakes on K; remove it, r climbs.

### 5) What you’d actually see in data when the system gets edgy

- **Critical slowing** near the bifurcation: rising autocorrelation and variance of E-field/LFP.
- **Frequency drop with amplitude growth** as you slide into seizure cycles (mass-model hallmark).
- **r(t) uptick** and longer phase-locking episodes across sites; bursts of high coherence that last too long for healthy gamma.

If you want a one-liner: bipolar–epilepsy genetics tilt single-cell **a,b,c,d** and network **w**’s so the cortex sits closer to a Hopf. Closer means more sensitivity to sleep loss, stress, stimulants, or inflammation flipping it into big, dumb synchrony. Physics does the drama; we supply the excuses.
