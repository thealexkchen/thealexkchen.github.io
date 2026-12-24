# Order vs index statistics

inspired by gwern

Yes. And this is where things get actually good instead of just sorting placements like little pebbles.

Strictly speaking, **order statistics** are the sample values after sorting them, like min, median, max, quantiles. An **index number** in standard statistics usually means a value measured relative to a base period, which is a different idea. So “index statistics” is not really the standard formal opposite of order statistics. But in the esports sense, the useful contrast is: **order stats sort placements; index stats preserve the tournament index or time order**. ([Wikipedia](https://en.wikipedia.org/wiki/Order_statistic))

That distinction matters a lot:

- **Order statistics** tell you about tails, spread, and best/worst finishes.
- **Time-indexed statistics** tell you about **streaks, regime shifts, collapse/recovery, patch sensitivity, and whether a player is a different organism on big stages**.

So the **most interesting index statistics** are usually these:

**1. Regime-switch index**

Does the player have distinct eras, like “mediocre for months, then suddenly lethal”? This is more interesting than raw variance because it detects phase changes rather than random wobble.

**2. Streak-length distribution**

Not just “how often top 4,” but “how long are the hot streaks and cold streaks?” Some players cluster their good results into bursts.

**3. Event-importance elasticity**

How much better or worse do they perform when the stakes go up? This is the “normal event vs giant stage” multiplier.

**4. Upset residual time series**

For each event, compare actual finish to what seed or Elo would have predicted. Then look at the sequence over time. That shows whether they are a stable overperformer, a stable fraud, or a chaos goblin.

**5. Patch/meta sensitivity**

How much does their performance swing when maps, meta, or prep incentives change?

**6. Clutch delta**

Difference between ordinary-match performance and elimination-match performance.

**7. Opponent-specific anisotropy**

Who becomes weirdly stronger or weaker against specific styles or players? Humans adore pretending this is mystical when it is often just geometry in disguise.

If you want the **players whose time-indexed stats would be most interesting**, I’d use this scout list:

### AoE2

**Vinchester**

Probably the best AoE2 index-stat answer. His public record includes the absurd sequence where he was the **reigning TTL Platinum champion**, then got **relegated to Gold League**, then bounced back with stronger runs. That is not just variance. That is a regime-switch machine. ([Liquipedia](https://liquipedia.net/ageofempires/Vinchester))

**Liereyy**

Great for **streakiness and bimodality**. His results page shows both **runner-up / first-place type outcomes** and also lower finishes like **9th-16th**, which makes his time series much more interesting than a smooth elite curve. ([Liquipedia](https://liquipedia.net/ageofempires/Liereyy/Results))

**ACCM**

Great for **meta sensitivity and oscillation around contender status**. His results include things like **5th at S-tier**, **5th-8th at A-tier**, **1st in weeklies**, and also **17th-32nd at A-tier**, which is exactly the kind of sequence where rolling-form and event-context indices become juicy. ([Liquipedia](https://liquipedia.net/ageofempires/ACCM/Results))

**Hearttt**

A strong “threshold-crosser” candidate. His results show a mix of **5th-8th at S-tier**, **1st at B-tier**, and **5th-6th at A-tier**, which makes him interesting for clutch delta and momentum metrics rather than pure top-end order stats. ([Liquipedia](https://liquipedia.net/ageofempires/Hearttt/Results))

**Mihai06**

Less famous, more statistically tasty. In Warlords IV he went **2-1 with a +2 map differential** in groups before losing in playoffs, which is the kind of profile where conditional and sequential stats are more informative than raw placements. ([Liquipedia](https://liquipedia.net/ageofempires/Warlords/4))

### SC2

**sOs**

Possibly the best overall **event-importance elasticity** example. He is the **only SC2 player to win two WCS Global Finals**, which screams “big-event transformation” more than “steady central tendency.” ([Liquipedia](https://liquipedia.net/starcraft2/SOs))

**Oliveira**

Maybe the cleanest **single-spike time-series anomaly** in SC2. Liquipedia and TeamLiquid both frame his **IEM Katowice 2023 world title** over Maru as one of the biggest upsets in SC2 history. That makes him amazing for upset-residual analysis and regime-change questions. ([Liquipedia](https://liquipedia.net/starcraft2/Oliveira))

**ByuN**

Excellent for **burstiness**. His results stream includes **1st, 2nd, 3rd-4th, and 5th-8th** finishes in close succession, which makes him much more interesting in rolling-window form than in a single sorted placement list. ([Liquipedia](https://liquipedia.net/starcraft2/ByuN/Results))

**Has**

Best for **opponent-specific anisotropy** and style-driven volatility. He is literally associated with the infamous **Polar Night Cannon Rush**, which is the sort of style that makes matchup-conditioned index stats much more informative than generic averages. ([Liquipedia](https://liquipedia.net/starcraft2/Has))

**Astrea**

Good for measuring the gap between “can win a serious regional” and “usually lives in the strong-but-not-dominant band.” He won **ESL SC2 Masters 2023 Summer: Americas** and qualified through the standings, which makes him a nice test case for momentum and big-event carryover. ([Liquipedia](https://liquipedia.net/starcraft2/ESL_Pro_Tour/2023/24/Masters/Summer/Regionals/AM))

So if you want the **single most interesting index statistics**, I would rank them:

1. **Regime-switch index**
2. **Upset residual over time**
3. **Event-importance elasticity**
4. **Streak-length distribution**
5. **Clutch delta**

And the best player archetypes for those are:

- **AoE2:** Vinchester, Liereyy, ACCM
- **SC2:** sOs, Oliveira, ByuN, Has

That’s the real split:

- **Order statistics** ask: how good are your best and worst finishes?
- **Index statistics** ask: what kind of creature are you over time?

The second question is usually more interesting. Naturally, because chronology is where human beings hide all their weird little curses.
