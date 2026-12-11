---
id: empirical_rule
type: Concept
domain: "Statistics & Probability"
aliases: ["68-95-99.7 rule", "three-sigma rule", "Chebyshev's theorem"]
tags: [lssbb/Concept, domain/statistics]
---
# Empirical Rule (68-95-99.7)

> For a normal distribution, about 68.27% of values lie within ±1σ of the mean, 95.45% within ±2σ and 99.73% within ±3σ. Chebyshev's inequality gives distribution-free minimums (at least 75% within ±2σ, 89% within ±3σ).

| Range | Normal | Chebyshev (any distribution) |
|---|---|---|
| μ ± 1σ | 68.27% | ≥ 0% |
| μ ± 2σ | 95.45% | ≥ 75% |
| μ ± 3σ | 99.73% | ≥ 88.9% |

**Why ±3σ control limits?** For a stable normal process, only about 0.27% of points (roughly 1 in 370) fall outside by chance. That is a reasonable balance between false alarms and missed signals ([[Control Limits]]). Shewhart also argued that 3σ limits work well economically for most distributions, not only the normal.

## Relationships

- **is part of**: [[Probability Distributions]]
- **uses**: [[Normal Distribution]]
- **is related to**: [[Control Limits]], [[Normal Distribution]], [[Standard Deviation]]
- **requires (prerequisite)**: [[Normal Distribution]]
- **is used by**: [[Control Limits]]
- **is a prerequisite for**: [[Control Limits]]
