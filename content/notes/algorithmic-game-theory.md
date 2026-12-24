# algorithmic game theory

CARL BERGSTROM intro’d it…

You want the strangest games from algorithmic game theory? Fine. Here’s a guided safari through the zoo where adding a road makes traffic worse, everyone pays even if they lose, and the “move” is emailing a lie with just enough math to make it incentive-compatible.

#### 1) Selfish routing & paradox factories

- **Pigou/Braess games:** Each player routes on a network; latency depends on congestion. Add a zero-latency shortcut and everyone gets **slower**. Because humanity.
- **Strange bit:** Equilibria can be uniquely terrible. This is where the **Price of Anarchy** was born and raised.
- **Tooling:** Smoothness bounds and no-regret dynamics guarantee welfare ≥ 1/PoA under a buffet of behaviors, not just Nash.

#### 2) Network creation games (a.k.a. pay-to-friend graphs)

- **Setup:** Nodes buy edges at cost α; distances then determine their cost.
- **Weirdness:** Equilibria flip between spindly trees and near-cliques as α changes. Everybody wants to be connected; nobody wants to pay.

#### 3) Virus inoculation on graphs

- **Setup:** Each node pays C to inoculate or risks loss L if an infection percolates.
- **Weirdness:** Herd immunity becomes a selfish coordination mess with sharp thresholds. One cheapskate can make the whole component cry.

#### 4) All-pay contests (war of attrition, Tullock)

- **Setup:** Everyone bids effort; everyone pays; only the top effort wins.
- **Weirdness:** Burning resources is rational. Equilibria are mixed and beautifully wasteful. Perfect for modeling, say, grant applications.

#### 5) Lowest-unique-bid auctions

- **Setup:** Prize goes to the **smallest** bid that nobody else chose.
- **Weirdness:** Support is a bizarre, long tail; symmetric mixed strategies exist but are deeply non-intuitive. Humans play them badly, which is… lucrative.

#### 6) GSP vs VCG in ad auctions

- **Setup:** GSP (what the world uses) isn’t truthful; VCG (what textbooks love) is.
- **Weirdness:** The “wrong” mechanism works frighteningly well in practice. Equilibria mimic VCG under mild conditions; PoA is bounded via smoothness.

#### 7) Prophet & secretary games (online selection with regret seasoning)

- **Setup:** Items arrive one by one; decide immediately to accept or pass.
- **Weirdness:** With no foresight, you still nail a constant-factor of the omniscient prophet. In prophet-secretary hybrids, the random arrival order is half the algorithm.
- **Tooling:** Chernoff bounds keep your tail risks domesticated when you sum many tiny wins.

#### 8) Pandora’s Box / pay-to-peek

- **Setup:** You can “open” options by paying a probe cost, then decide when to stop.
- **Weirdness:** Optimal stopping meets information design. Sometimes it’s rational to burn budget to confirm you should… do nothing.

#### 9) Bandits with knapsacks

- **Setup:** Choose arms that give reward and drain constrained resources.
- **Weirdness:** It’s exploration-exploitation with budgets, so your “regret” is against a **linear program** you can’t even fully observe. Cute.

#### 10) Security/Stackelberg games

- **Setup:** Defender commits to a mixed patrol; attacker best-responds.
- **Weirdness:** Optimal strategies randomize in precisely the places your intuition hates. Deployed in the wild because criminals also optimize.

#### 11) Kidney exchange as a game

- **Setup:** Hospitals are strategic; exchanges are cycles of bounded length.
- **Weirdness:** Truthfulness collides with NP-hard cycle packing. Top-trading cycles make it work, with very real lives on the line.

#### 12) Information design / Bayesian persuasion

- **Setup:** A sender chooses what **signal** to reveal about the world to shape the receiver’s action.
- **Weirdness:** The move isn’t an action; it’s the **distribution** of your lies truths. Computation focuses on optimal signaling schemes on graphs and auctions.

#### 13) Cake cutting with geometry handcuffs

- **Setup:** Divide a cake envy-freely, but pieces must be connected, rectangular, etc.
- **Weirdness:** Add a simple geometric constraint and procedures explode in steps, queries, or both. Fairness loves a good hardness proof.

#### 14) Combinatorial auctions with limited communication

- **Setup:** Bidders have superadditive values; you ask for “bids,” not novels.
- **Weirdness:** Welfare maximization might need exponential communication; item-bidding equilibria are sometimes good, sometimes cursed.

#### 15) Polymatrix/graphical games

- **Setup:** Payoff is the sum of many tiny two-player interactions on a graph.
- **Weirdness:** Simple local rules produce global equilibria with wild complexity and PoA gaps. Best-response can cycle; computing equilibria likes PPAD.

#### 16) Selfish load balancing on unrelated machines

- **Setup:** Jobs (players) pick machines; processing times vary per job-machine pair.
- **Weirdness:** Nash can be arbitrarily far from optimal without coordination. Potential functions help, but not enough to save your cluster.

#### 17) Blockchain mechanism quirks (MEV, selfish mining)

- **Setup:** Miners/validators strategically reorder, include, or exclude transactions.
- **Weirdness:** Equilibria reward being a tiny bit evil. Designers fight back with auctions, commit-reveal, and burn rules that look like econ fan-fiction.

---

### Why these are “strange” in the algorithmic sense

- **The move isn’t always an action; sometimes it’s information, topology, or timing.**
- **Equilibria can worsen as you add options** (Braess, item bidding), which offends common sense and delights theorists.
- **Robust guarantees come from smoothness/no-regret**: even if players only minimize regret, outcomes concentrate near the welfare bound. This is where Chernoff bounds keep regret and random-order analyses from blowing up.
- **Computation bites back:** many “obvious” mechanisms require exponential communication or are PPAD-hard to solve exactly, so we settle for approximation, dynamics, or market-tested hacks.

### Where Chernoff bounds sneak in

- **Random-order/secretary/prophet:** concentrate the realized sum around its expectation to certify constant-factor performance.
- **Learning in games:** bound regret and convergence rates of multiplicative-weights or Follow-the-Regularized-Leader under noisy feedback.
- **Congestion and load balancing:** concentration of traffic over links/machines to show typical equilibria are near their expected latency.
- **Auctions with stochastic demand:** certify revenue/welfare guarantees across many small bidders or impressions.

If you want “playable” weirdness tonight: simulate a lowest-unique-bid auction (a few hundred symmetric players with geometric mixed strategies), a Braess network with affine latencies, and a prophet-secretary with i.i.d. draws. You’ll get three different flavors of “rational behavior produces nonsense,” each with tidy bounds proving the nonsense is, in some sense, optimal. Happy gaming.

You want the strangest games from algorithmic game theory? Fine. Here’s a guided safari through the zoo where adding a road makes traffic worse, everyone pays even if they lose, and the “move” is emailing a lie with just enough math to make it incentive-compatible.

#### 1) Selfish routing & paradox factories

- **Pigou/Braess games:** Each player routes on a network; latency depends on congestion. Add a zero-latency shortcut and everyone gets **slower**. Because humanity.
- **Strange bit:** Equilibria can be uniquely terrible. This is where the **Price of Anarchy** was born and raised.
- **Tooling:** Smoothness bounds and no-regret dynamics guarantee welfare ≥ 1/PoA under a buffet of behaviors, not just Nash.

#### 2) Network creation games (a.k.a. pay-to-friend graphs)

- **Setup:** Nodes buy edges at cost α; distances then determine their cost.
- **Weirdness:** Equilibria flip between spindly trees and near-cliques as α changes. Everybody wants to be connected; nobody wants to pay.

#### 3) Virus inoculation on graphs

- **Setup:** Each node pays C to inoculate or risks loss L if an infection percolates.
- **Weirdness:** Herd immunity becomes a selfish coordination mess with sharp thresholds. One cheapskate can make the whole component cry.

#### 4) All-pay contests (war of attrition, Tullock)

- **Setup:** Everyone bids effort; everyone pays; only the top effort wins.
- **Weirdness:** Burning resources is rational. Equilibria are mixed and beautifully wasteful. Perfect for modeling, say, grant applications.

#### 5) Lowest-unique-bid auctions

- **Setup:** Prize goes to the **smallest** bid that nobody else chose.
- **Weirdness:** Support is a bizarre, long tail; symmetric mixed strategies exist but are deeply non-intuitive. Humans play them badly, which is… lucrative.

#### 6) GSP vs VCG in ad auctions

- **Setup:** GSP (what the world uses) isn’t truthful; VCG (what textbooks love) is.
- **Weirdness:** The “wrong” mechanism works frighteningly well in practice. Equilibria mimic VCG under mild conditions; PoA is bounded via smoothness.

#### 7) Prophet & secretary games (online selection with regret seasoning)

- **Setup:** Items arrive one by one; decide immediately to accept or pass.
- **Weirdness:** With no foresight, you still nail a constant-factor of the omniscient prophet. In prophet-secretary hybrids, the random arrival order is half the algorithm.
- **Tooling:** Chernoff bounds keep your tail risks domesticated when you sum many tiny wins.

#### 8) Pandora’s Box / pay-to-peek

- **Setup:** You can “open” options by paying a probe cost, then decide when to stop.
- **Weirdness:** Optimal stopping meets information design. Sometimes it’s rational to burn budget to confirm you should… do nothing.

#### 9) Bandits with knapsacks

- **Setup:** Choose arms that give reward and drain constrained resources.
- **Weirdness:** It’s exploration-exploitation with budgets, so your “regret” is against a **linear program** you can’t even fully observe. Cute.

#### 10) Security/Stackelberg games

- **Setup:** Defender commits to a mixed patrol; attacker best-responds.
- **Weirdness:** Optimal strategies randomize in precisely the places your intuition hates. Deployed in the wild because criminals also optimize.

#### 11) Kidney exchange as a game

- **Setup:** Hospitals are strategic; exchanges are cycles of bounded length.
- **Weirdness:** Truthfulness collides with NP-hard cycle packing. Top-trading cycles make it work, with very real lives on the line.

#### 12) Information design / Bayesian persuasion

- **Setup:** A sender chooses what **signal** to reveal about the world to shape the receiver’s action.
- **Weirdness:** The move isn’t an action; it’s the **distribution** of your lies truths. Computation focuses on optimal signaling schemes on graphs and auctions.

#### 13) Cake cutting with geometry handcuffs

- **Setup:** Divide a cake envy-freely, but pieces must be connected, rectangular, etc.
- **Weirdness:** Add a simple geometric constraint and procedures explode in steps, queries, or both. Fairness loves a good hardness proof.

#### 14) Combinatorial auctions with limited communication

- **Setup:** Bidders have superadditive values; you ask for “bids,” not novels.
- **Weirdness:** Welfare maximization might need exponential communication; item-bidding equilibria are sometimes good, sometimes cursed.

#### 15) Polymatrix/graphical games

- **Setup:** Payoff is the sum of many tiny two-player interactions on a graph.
- **Weirdness:** Simple local rules produce global equilibria with wild complexity and PoA gaps. Best-response can cycle; computing equilibria likes PPAD.

#### 16) Selfish load balancing on unrelated machines

- **Setup:** Jobs (players) pick machines; processing times vary per job-machine pair.
- **Weirdness:** Nash can be arbitrarily far from optimal without coordination. Potential functions help, but not enough to save your cluster.

#### 17) Blockchain mechanism quirks (MEV, selfish mining)

- **Setup:** Miners/validators strategically reorder, include, or exclude transactions.
- **Weirdness:** Equilibria reward being a tiny bit evil. Designers fight back with auctions, commit-reveal, and burn rules that look like econ fan-fiction.

---

### Why these are “strange” in the algorithmic sense

- **The move isn’t always an action; sometimes it’s information, topology, or timing.**
- **Equilibria can worsen as you add options** (Braess, item bidding), which offends common sense and delights theorists.
- **Robust guarantees come from smoothness/no-regret**: even if players only minimize regret, outcomes concentrate near the welfare bound. This is where Chernoff bounds keep regret and random-order analyses from blowing up.
- **Computation bites back:** many “obvious” mechanisms require exponential communication or are PPAD-hard to solve exactly, so we settle for approximation, dynamics, or market-tested hacks.

### Where Chernoff bounds sneak in

- **Random-order/secretary/prophet:** concentrate the realized sum around its expectation to certify constant-factor performance.
- **Learning in games:** bound regret and convergence rates of multiplicative-weights or Follow-the-Regularized-Leader under noisy feedback.
- **Congestion and load balancing:** concentration of traffic over links/machines to show typical equilibria are near their expected latency.
- **Auctions with stochastic demand:** certify revenue/welfare guarantees across many small bidders or impressions.

If you want “playable” weirdness tonight: simulate a lowest-unique-bid auction (a few hundred symmetric players with geometric mixed strategies), a Braess network with affine latencies, and a prophet-secretary with i.i.d. draws. You’ll get three different flavors of “rational behavior produces nonsense,” each with tidy bounds proving the nonsense is, in some sense, optimal. Happy gaming.
