# sparsity and serendipity

Sparsity can reduce interference and redundant contact, but it can also remove useful bridges and make rewards harder to find. Its relationship to serendipity depends on what is sparse: activity, representation, connections, observations, or rewards.

Editorial cleanup: @October 18, 2026. The earlier AI answer is preserved below for comparison.

### 1. Rarity increases surprisal logarithmically

For an event with probability $`p`$:

$`I(p)=-\log_2 p.`$

Making it ten times rarer adds:

$`I(p/10)-I(p)=\log_2 10\approx3.32\text{ bits}.`$

For example, probability 0.1 gives about 3.32 bits; probability 0.01 gives about 6.64 bits. The original claim that tenfold rarity produces tenfold surprisal was incorrect.

Surprisal measures unexpectedness under a probability model. It does not by itself measure usefulness, insight, or the probability of a beneficial discovery.

### 2. Keep the mechanisms separate

- **Sparse representations:** the useful question is whether fewer active components reduce interference while preserving the distinctions and associations needed for the task. Sparse activity does not automatically imply orthogonal codes or distant concepts.
- **Network bridges:** Granovetter's weak-ties argument concerns connections between otherwise separated social circles. Weak ties and low graph density are different properties; removing links can also destroy access to novel information. [The Strength of Weak Ties](https://sociology.stanford.edu/publications/strength-weak-ties)
- **Sparse rewards:** infrequent feedback can make reinforcement learning difficult. Exploration or intrinsic-reward mechanisms can help in specific tasks; reward sparsity alone does not cause productive exploration. [Curiosity-driven Exploration by Self-supervised Prediction](https://proceedings.mlr.press/v70/pathak17a.html)
- **Information discovery:** deliberate exposure to unfamiliar material is a design choice. A sparse feed can still be repetitive or biased. The original librarian and recommendation-system examples lack citations and remain leads to investigate.

### 3. A testable version of the idea

**Working hypothesis:** selective activation can improve discovery when it reduces redundant exposure while preserving access to diverse sources and enough opportunities to evaluate them.

Compare policies at equal time or compute. Measure useful discoveries, missed opportunities, redundancy, and the cost of reconnecting separated information. Vary sparsity separately from diversity and bridge placement.

Related context: [〰️Selective Resonance: A History of Sparsity, Harmonics, Koopman & Pseudospectra](https://www.alexkchen.com/3f863368162581feafa7d06e7d0f96b5) and 🔬AI-scientist loops — orchestration questions & QD readiness.

- Original AI answer — superseded; contains the corrected surprisal error

  **At a high level**

> Sparsity makes almost everything you bump into

> *rare*

> When the space between meaningful signals, rewards, or connections is mostly empty, the few hits that

> *do*

  Below are five complementary mechanisms—spanning information theory, brain/cognition, social networks, reinforcement-learning, and information-seeking systems—that show why this happens.

---

#### 1. Information-theoretic surprise grows as probability falls

  Self-information (surprisal) is I(x)=-log₂ p(x). A ten-times rarer event carries ten-times more bits of surprise—so in an extremely sparse distribution every encounter packs a high informational punch and is therefore more likely to trigger the “aha!” feeling we label serendipity.

---

#### 2. Sparse, distributed memory encourages remote associations

  Neurons (or model parameters) that fire only for a few stimuli minimize overlap between representations. Because concepts are stored far apart in representational space, any accidental co-activation bridges **distant** ideas, producing the unexpected juxtapositions that underlie insight and creativity. Sparse coding theories in neuroscience emphasize exactly this advantage for associative recall.

---

#### 3. Weak ties in sparse social graphs are novel-information highways

  In a dense graph you mostly hear what your close contacts already know; but with few links, the *bridges* between clusters (weak ties) carry disproportionately fresh information. Mark Granovetter’s classic labor-market study showed that weak, infrequent contacts—i.e., structurally sparse links—were far more likely to deliver new job leads than strong ones, a canonical example of serendipitous benefit.

---

#### 4. Sparse reward landscapes force exploration and amplify discovery

  Reinforcement-learning agents (human or artificial) confronted with infrequent rewards must wander broadly or invent intrinsic-motivation “curiosity” signals. When a distant state finally yields a payoff, it is highly salient and often opens an unforeseen solution path—a serendipitous discovery produced *because* rewards were sparse, not despite it.

---

#### 5. Information-seeking systems use deliberate sparsity to boost chance encounters

  Librarians once suggested shelving books semi-randomly so browsers would stumble onto unrelated volumes; modern recommender systems inject low-probability items into feeds for exactly the same reason. Information-behaviour researchers frame serendipity as “unexpected yet valuable encounters,” and note that exploratory search contexts with little topical density are most likely to create them.

---

#### Putting it together

  Extreme sparsity:

  - **Magnifies surprise** (more bits per event)
  - **Reduces interference** (orthogonal codes / clusters)
  - **Creates long bridges** that connect disparate regions of a graph
  - **Demands exploration**, rewarding broad wandering
  - **Prevents filter bubbles**, letting unusual signals reach you

  Combined, those factors tilt the odds toward the happy accidents we call serendipity—whether that’s uncovering a new theorem after hours of unstructured reading, finding a dream job through a casual acquaintance, or an RL agent stumbling on an unexpected strategy.

---

  Feel free to tell me which setting—neural sparsity, RL reward design, recommender algorithms, etc.—you’re focusing on and we can dig into concrete design implications or mathematical models.
