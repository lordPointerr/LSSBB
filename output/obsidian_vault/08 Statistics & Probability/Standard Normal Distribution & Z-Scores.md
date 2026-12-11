---
id: standard_normal_z
type: Distribution
domain: "Statistics & Probability"
aliases: ["Z distribution", "Z-score", "Z table", "standard score", "Phi"]
tags: [lssbb/Distribution, domain/statistics]
---
# Standard Normal Distribution & Z-Scores

> The normal distribution with mean 0 and standard deviation 1. Any normal value converts to a Z-score, Z = (x − μ)/σ, the number of standard deviations from the mean, which allows probabilities to be read from one table (Φ).

```formula
Z = (x − μ) / σ            P(X ≤ x) = Φ(Z)
```
| Z | Φ(Z) | Two-sided tail area |
|---|---|---|
| 1.000 | 0.8413 | 0.3173 |
| 1.645 | 0.9500 | 0.1000 |
| 1.960 | 0.9750 | 0.0500 |
| 2.576 | 0.9950 | 0.0100 |
| 3.000 | 0.99865 | 0.0027 |
| 4.500 | 0.9999966 | (one-sided 3.4 ppm) |

**Example:** USL = 50.0, μ = 48.5, σ = 0.6 gives Z_USL = 2.5, so P(X > USL) = 1 − Φ(2.5) = **0.0062** (6,210 ppm).

## Relationships

- **is part of**: [[Probability Distributions]]
- **is a type of**: [[Normal Distribution]]
- **is related to**: [[Normal Distribution]], [[One-Sample Z-Test]], [[Sigma Level (Process Sigma)]], [[Test Statistic & Critical Value]], [[Z-Bench (Benchmark Z)]]
- **requires (prerequisite)**: [[Normal Distribution]]
- **is used by**: [[Capability for Attribute Data]], [[One-Sample Z-Test]], [[Sigma Conversion Table (DPMO ↔ σ)]], [[Sigma Level (Process Sigma)]], [[Z-Bench (Benchmark Z)]]
- **is a prerequisite for**: [[Sigma Level (Process Sigma)]]
