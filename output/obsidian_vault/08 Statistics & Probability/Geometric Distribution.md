---
id: geometric_distribution
type: Distribution
domain: "Statistics & Probability"
aliases: ["Geometric"]
tags: [lssbb/Distribution, domain/statistics]
---
# Geometric Distribution

> The distribution of the number of trials until (and including) the first event, P(X = k) = (1 − p)^(k−1)·p, with mean 1/p. It is used to monitor rare events by counting the units or days between them (g charts).

```formula
P(X = k) = (1 − p)^(k − 1) · p        E[X] = 1/p        Var = (1 − p)/p²
```
**Example:** if p(infection per surgery) = 0.004, the expected number of surgeries until the next infection is 1/0.004 = **250**. A [[g Chart & t Chart (Rare Events)]] plots the number of cases between events. A sudden drop in "cases between" signals that the rate has gone up.

The geometric distribution is memoryless (the discrete analogue of the exponential).

## Relationships

- **is part of**: [[Probability Distributions]]
- **is related to**: [[Binomial Distribution]], [[g Chart & t Chart (Rare Events)]]
- **is used by**: [[g Chart & t Chart (Rare Events)]]
