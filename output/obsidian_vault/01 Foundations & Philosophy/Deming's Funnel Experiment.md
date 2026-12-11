---
id: funnel_experiment
type: Concept
domain: "Foundations & Philosophy"
aliases: ["Funnel experiment", "Nelson funnel", "four rules of the funnel"]
tags: [lssbb/Concept, domain/foundations]
---
# Deming's Funnel Experiment

> A demonstration, popularized by Deming, that dropping marbles through a funnel onto a target and "correcting" the funnel position after each drop by three different rules always makes results worse than leaving the stable process alone.

### Setup
A funnel is held above a target on a table. Marbles are dropped through it and their landing points are marked. Four rules for moving the funnel are compared:

| Rule | Adjustment after each drop | Result |
|---|---|---|
| 1 | **Leave the funnel over the target** | Stable, smallest variation (the baseline) |
| 2 | Move the funnel from **its current position** by minus the last error | Stable but variance ×2 (σ ×1.41) |
| 3 | Set the funnel **relative to the target** at minus the last error (over-correct) | Unstable: oscillates and explodes |
| 4 | Set the funnel **over the last landing spot** | Random walk: drifts away without limit |

### Real-world analogues
- **Rule 2:** an operator compensates for the last part's error, or a budget is adjusted by last month's variance.
- **Rule 3:** over-reactive policy swings, the "bullwhip" in supply chains.
- **Rule 4:** "train the trainer" chains where each generation copies the last (skills drift), or cutting each part to match the previous part instead of a master.


> [!example] Computed worked example: Deming's four funnel rules, simulated

> Each drop lands at *funnel position + random error* (error σ = 1, target = 0). The four adjustment rules are simulated over 50 drops, repeated 4,000 times (seed 1950):
>
> | Rule | Adjustment | σ of all drops | σ at drop 50 | Behaviour |
> | :--- | :--- | ---: | ---: | :--- |
> | 1 | Leave the funnel over the target | 1.00 | 1.00 | Stable; σ = 1 (baseline) |
> | 2 | Move funnel by −(last error) from its current position | 1.41 | 1.42 | Stable but σ ≈ √2 = 1.41 |
> | 3 | Set funnel at −(last error) relative to target | grows | 7.15 | Unstable: swings grow like √k |
> | 4 | Set funnel over the last landing spot | grows | 7.18 | Random walk: drifts away like √k |
>
> ![[funnel_rules_1.svg]]
> *One simulated run of 50 drops per rule. Every adjustment rule makes the result worse than leaving a stable process alone.*
>
> **Interpretation:** any rule that reacts to individual results of a stable process (rules 2–4) increases variation. Rule 2 doubles the variance; rules 3 and 4 make the process unstable. The cure is to leave a stable process alone and improve the system, or to react only to statistical signals ([[Control Chart]]).


## Relationships

- **is part of**: [[Variation & Process Thinking]]
- **illustrates**: [[Common Cause Variation]], [[Tampering (Over-adjustment)]]
- **was developed / popularized by**: [[W. Edwards Deming]]
- **is related to**: [[Tampering (Over-adjustment)]]
