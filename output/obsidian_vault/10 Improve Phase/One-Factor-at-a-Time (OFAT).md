---
id: ofat
type: Concept
domain: "Improve Phase"
aliases: ["OFAT", "one variable at a time", "OVAT", "change one thing at a time"]
tags: [lssbb/Concept, domain/improve]
---
# One-Factor-at-a-Time (OFAT)

> The intuitive but inefficient approach of varying one factor while holding the others constant. It needs more runs for the same precision, cannot detect interactions, and can miss the true optimum, which is why designed experiments are preferred.

### Why it fails
- **Interactions are invisible.** If the best temperature depends on pressure, OFAT finds a "best" temperature at the current pressure only.
- **False optimum on a ridge:** on a diagonal ridge-shaped response, OFAT moves along the axes and stops at a point that is better than the start but far below the true peak.
- **Inefficient:** to estimate each effect with the same precision as a 2³ factorial (8 runs, each effect averaged over 4 vs 4), OFAT needs about 16 runs.

**When it is acceptable:** quick exploratory checks of a single suspected X, or when physics guarantees there are no interactions (rare).

## Relationships

- **is part of**: [[DOE Fundamentals & Planning]]
- **contrasts with**: [[Design of Experiments (DOE)]]
- **is related to**: [[Design of Experiments (DOE)]], [[Interaction Effect]]
