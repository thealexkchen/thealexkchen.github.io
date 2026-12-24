# Bursts

> 🤖 **Raw model output** — unedited transcript.

> **What's in here:** a formal mechanism for bursts, proposed under the name **"critical resonant bridge ignition."** Three ingredients must coincide: near-critical excitability (spectral radius ≈ 1), transient phase alignment between two modules' spectral modes, and *sparse* bridge coupling. The sparse bridge doesn't need to be strong — it needs to be strong *at the right phase window*, which turns it into a temporal ignition gate. Extends to Hodge Laplacians so that circulating edge-flows in one module can phase-match a propagation channel in another, and to a three-module version where C fires only on a joint A+B phase relation (genuine synergy, not pairwise).

> **Worth noting:** this is a mathematical model of exactly the social function described on the main profile — a sparse, high-betweenness bridge that does nothing for long stretches, then ignites when two communities briefly align. The note and the self-description are the same structure at different scales.

Yes. That is a very real mechanism. The clean name for it would be something like:

[

\boxed{

\text{critical resonant bridge ignition}

}

]

because apparently “two modules line up their internal spectral modes and then briefly set the network on fire” was too honest for conference prose. ⚡🧠

### Core idea

Bursts can arise when three things coincide:

[

\boxed{

\text{near-critical excitability}

\text{phase alignment}

\text{sparse bridge coupling}

}

]

A module can sit near a threshold. Nothing dramatic happens until another module’s oscillatory mode aligns with it through a bridge. Then a tiny input becomes a burst.

So:

[

\text{phase alignment} \Rightarrow \text{bridge opens}

]

[

\text{criticality} \Rightarrow \text{small bridge input amplifies}

]

[

\text{sparse modular structure} \Rightarrow \text{burst stays structured instead of becoming global mush}

]

---

### The useful mathematical picture

Suppose module (A) and module (B) each have their own Laplacian eigendecomposition:

[

L_A u^A_k = \lambda^A_k u^A_k

]

[

L_B u^B_l = \lambda^B_l u^B_l

]

Their activity can be written as modal activity:

[

x_A(t)=\sum_k a_k(t)u^A_k

]

[

x_B(t)=\sum_l b_l(t)u^B_l

]

where the coefficients can have phases:

[

a_k(t)=r^A_k(t)e^{i\phi^A_k(t)}

]

[

b_l(t)=r^B_l(t)e^{i\phi^B_l(t)}

]

Now a sparse bridge (W_{AB}) couples only some boundary/gateway modes:

[

K_{kl}= (u^A_k)^T W_{AB} u^B_l

]

The bridge is strongest when:

[

K_{kl} \text{ is large}

]

and the phases align:

[

\phi^A_k(t)-\phi^B_l(t)\approx 0

]

or, more generally:

[

n\phi^A_k(t)-m\phi^B_l(t)\approx \text{constant}

]

for cross-frequency locking.

Then the effective drive is something like:

[

D_{AB}(t)

\sim

K_{kl} r^A_k(t)r^B_l(t)\cos(\phi^A_k(t)-\phi^B_l(t))

]

A burst happens when:

[

D_{AB}(t) > \theta_B - x_B(t)

]

So the bridge does not need to be always strong. It just needs to become strong **at the right phase window**.

That is the whole magic trick. A sparse bridge becomes a temporal ignition gate.

---

### Criticality makes the burst possible

Near criticality, the system has gain close to one:

[

\sigma \approx 1

]

or, in linearized dynamics:

[

\rho(J)\approx 1

]

where (\rho(J)) is the spectral radius of the effective propagation operator.

Then:

- if (\rho(J)<1), perturbations die,
- if (\rho(J)>1), activity explodes,
- if (\rho(J)\approx1), perturbations can become structured bursts or avalanches.

So phase alignment provides the spark:

[

\text{aligned modes} \Rightarrow \text{input pulse}

]

and criticality provides the amplification:

[

\text{near-critical gain} \Rightarrow \text{burst}

]

This is why bursts can be sparse, sudden, and state-dependent.

---

### Where Hodge/Laplacian spectra enter

For ordinary node activity, graph Laplacian modes are enough:

[

L_0

]

But if the relevant signal lives on **edges**, **flows**, **cycles**, or **higher-order interactions**, then Hodge Laplacians matter:

[

L_q = B_q^\top B_q + B_{q+1}B_{q+1}^\top

]

where (q=0) is node signals, (q=1) is edge flows, (q=2) is triangle/face signals, etc.

A Hodge decomposition separates edge-flow-like activity into:

[

\text{gradient} + \text{curl} + \text{harmonic}

]

Roughly:

| Component | Meaning |
| --- | --- |
| Gradient | source-to-sink flow |
| Curl | local circulation around loops |
| Harmonic | global cycle flow not explained locally |

So a burst could happen not only when node oscillators align, but when **flow modes** align.

Example:

[

\phi^{A,\text{curl}}\_k(t)

\approx

\phi^{B,\text{curl}}\_l(t)

]

or:

[

\phi^{A,\text{harmonic}}\_k(t)

\approx

\phi^{B,\text{gradient}}\_l(t)+\delta

]

That means a circulating flow in one module can phase-match a propagation channel in another module.

Very “the topology coughed and cognition happened.” 🌀

---

### Important correction: the spectra do not need to be identical

When you say:

> two separate oscillators with distinct Hodge/Laplacian spectral decompositions

that is fine, but the alignment is not usually:

[

u^A_k = u^B_l

]

because the modules have different geometries.

The alignment happens in a **shared bridge/interface space**.

So instead of comparing the full modes directly, compare their projections onto gateways:

[

y_A(t)=P_A x_A(t)

]

[

y_B(t)=P_B x_B(t)

]

Then phase-locking means:

[

\arg(y_A(t))-\arg(y_B(t))\approx \text{constant}

]

The modes are different internally, but they can still line up at the bridge.

This is exactly why sparse bridge nodes matter. They provide a common boundary where incompatible internal geometries can still communicate.

---

### Higher-order bridge version

For a three-module bridge:

[

(A,B)\rightarrow C

]

module (C) ignites only when (A) and (B) jointly align:

[

D_C(t)

\sim

K_{klm}r^A_k r^B_l r^C_m

\cos(\phi^A_k+\phi^B_l-\phi^C_m)

]

A burst occurs when:

[

D_C(t)>\theta_C

]

This gives you a true higher-order burst trigger:

[

\boxed{

\text{module C activates only when A and B form the right joint phase relation}

}

]

Not pairwise A-to-C. Not pairwise B-to-C. The bridge is combinatorial.

That is much closer to synergy:

[

\text{A alone: no burst}

]

[

\text{B alone: no burst}

]

[

\text{A+B aligned: burst}

]

The network gods briefly stop being boring.

---

### So the answer is yes

Bursts can absolutely happen through:

[

\boxed{

\text{criticality + phase alignment between module spectra + sparse bridge coupling}

}

]

The best formulation is:

[

\boxed{

\text{Bursts occur when projected spectral/Hodge modes across distinct modules become transiently phase-aligned, causing sparse bridges to cross an excitability threshold in a near-critical system.}

}

]

Or even more compactly:

[

\boxed{

\text{critical resonant coupling across modular spectral boundaries}

}

]

This gives you transient, structured, higher-order bursts without requiring all nodes to be densely connected. The modules keep their identities, the bridges only ignite during alignment windows, and the system avoids becoming a synchronized neurological casserole.
