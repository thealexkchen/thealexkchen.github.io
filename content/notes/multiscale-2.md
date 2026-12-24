# multiscale

> 🤖 **Raw model output** — unedited transcript.

> **What's in here:** a variance budget for cellular noise — where unpredictability is actually manufactured. Answer: at interfaces and gates (plasma membrane, ER–mitochondria contacts, nuclear pores), not in bulk cytosol, because those are small-N, high-gain, valve-like regions where CV ≈ 1/√N bites. Includes rough percentage slices by timescale and a practical modeling recipe (stochastic flux BCs, two-state bursting, hybrid SSA–PDE). Physics twin: [Multiscale](https://www.alexkchen.com/2a8633681625800c9291cc56c185f7a8).

Short answer: most cellular unpredictability is born at **interfaces and gates**. The bulk cytosol is a big diffuser; the sharp, thin, high-gain places are where noise gets amplified and turned into bursts, thresholds, and regime switches.

If you want a rough variance budget without pretending there’s a universal number (there isn’t), think in **timescales**:

- **Milliseconds to seconds:** boundary layers and transport gates dominate the randomness.
- **Minutes to hours:** chromatin/transcriptional bursting and network nonlinearities take over.
- **Hours to days:** environment/exposome and cell-cycle state set the floor and kick the system between regimes.

Below is a pragmatic, “how much and why” map by interface. Treat the percentages as order-of-magnitude slices you calibrate per system, not commandments.

## Where the unpredictability actually comes from

### Plasma membrane ↔ interstitial fluid/blood/exposome

- **Why noisy:** ligand arrival is discrete (shot noise), receptors cluster and uncluster, channels gate stochastically, endocytosis happens in bursts. Microdomains near the membrane are reaction-limited, so tiny copy-number fluctuations become macroscopic decisions.
- **Upshot:** this interface can contribute **~15–35%** of variance in fast signaling outputs (seconds to minutes) and seed longer-term variability by triggering cascades. In vivo, exposome swings can push that higher.

### ER–mitochondria contacts and IMM/OMM (TIM/TOM, MCU/NCX, ANT, ATP synthase)

- **Why noisy:** Ca²⁺ “hotspots” at MAMs are nanoscale and intermittent; proton motive force forms nanodomains along cristae; protein import/export is a gated queue; a few pores or channels make the difference between plenty of ATP and a local drought. Rare events (e.g., brief mPTP openings) are low-probability, high-impact tail risks.
- **Upshot:** contributes **~10–25%** to variability in energetic and Ca²⁺-coupled signaling on subsecond to minute scales; effects echo into metabolism and gene regulation.

### Nuclear envelope ↔ nucleoplasm (NUPs, karyopherins; transcriptional bursting)

- **Why noisy:** nuclear pores are finite, cargoes compete, and promoter states flicker. Transport and bursty initiation create heavy-tailed mRNA distributions; small changes in residence time produce big fold-changes downstream.
- **Upshot:** **~10–20%** of variance in protein levels over minutes to hours is often traceable to this gate plus promoter kinetics; for some genes it’s the main act.

### Cytosol (bulk)

- **Why mostly tame:** diffusion is fast; many metabolites are buffered.
- **Where it matters:** when copy numbers are small (TFs, kinases at microdomains) or reactions are diffusion-limited near surfaces.
- **Upshot:** **~10–20%** intrinsic reaction noise for many pathways, rising when N is small or you park reactions on membranes/condensates.

### Plasma membrane ↔ outside world long-range (blood/interstitial dynamics)

- **Why noisy:** hormones, cytokines, nutrients are driven by upstream physiology and environment. Inputs arrive as colored noise with pulses, diurnal structure, and rare spikes.
- **Upshot:** extrinsic forcing contributes **~10–30%** of downstream variance over hours to days, bigger in primary cells and tissues than in cushy cell culture.

## Why boundary layers are such chaos multipliers

- **Small N, big gain:** in nanodomains (Debye-thin electrostatics, tens-of-nanometers Ca²⁺/H⁺ pockets), counts are single-digits to hundreds. CV ≈ 1/√N is brutal, and local kinetics have high sensitivity.
- **Valves and thresholds:** channels, pores, and transporters behave like digital valves. Telegraph-style gating injects 1/f and burst noise that downstream nonlinearities happily amplify.
- **Damköhler ≈ 1 trouble zone:** at interfaces, reaction and diffusion timescales match, so tiny parameter nudges flip you between diffusion-limited and reaction-limited regimes.
- **Rare events rule tails:** necking of cristae, brief pore openings, receptor mega-clusters. You can get the mean right and still blow the risk.

## A cleaner way to think about “how much”

Do a **variance budget** on your actual output Y (e.g., nuclear NF-κB, ATP/ADP, a target gene’s protein):

\mathrm{Var}(Y)=V_{\text{membrane}}+V_{\text{mito}}+V_{\text{nucleus}}+V_{\text{cytosol}}+V_{\text{environment}}+V_{\text{measurement}}

Estimate each term by toggling modules stochastically in silico or experimentally:

- **Membrane:** treat receptor binding and channel gating as **inhomogeneous Poisson/telegraph** processes; include clustering-dependent on-rates.
- **Mito:** model Ca²⁺ microdomains and proton nanodomains with **stochastic flux BCs** at IMM/OMM; include rare-event channels (mPTP) as a separate state.
- **Nucleus:** use a **two-state (bursting) transcription model** plus stochastic nuclear import.
- **Cytosol:** **RDME or hybrid SSA–PDE** to capture small-number effects near surfaces.
- **Environment:** drive boundary ligand/nutrient concentrations with measured colored noise (Ornstein–Uhlenbeck plus jumps).

You’ll usually find:

- Fast outputs: V_{\text{membrane}} + V_{\text{mito}} \gtrsim V_{\text{cytosol}}.
- Slow outputs: V_{\text{nucleus}} + V_{\text{environment}} climb as the integrator soaks up external fluctuations and promoter state changes.

## Practical knobs that actually move the needle

- **Coat the interfaces with the right math:** Robin/flux boundary conditions with stochastic terms, not constant Dirichlet fantasies.
- **Rescale the thin stuff:** derive interface laws via matched asymptotics so your “boundary layer PDE” has the right balances, then couple to a coarser bulk.
- **Hybridize:** PDE in bulk + SSA for low-copy reactions + telegraph processes for gates. Saves compute, keeps the noise real.
- **Quantify rare events:** explicit hazard models for rupture/opening/fission; don’t let them hide in Gaussian closures.
- **Measure the driver:** if the exposome matters, record it and feed it in. Blind guessing at the boundary guarantees fake predictability.

Bottom line: unpredictability in cells is mostly manufactured at **interfaces that act like noisy valves** and then **amplified by nonlinear networks**. The bulk is the courier; the borders start the fights.
