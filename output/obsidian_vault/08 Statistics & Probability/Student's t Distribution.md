---
id: t_distribution
type: Distribution
domain: "Statistics & Probability"
aliases: ["t distribution", "Student t", "Student's t"]
tags: [lssbb/Distribution, domain/statistics]
---
# Student's t Distribution

> A symmetric, bell-shaped distribution with heavier tails than the normal, indexed by degrees of freedom. It describes the standardized sample mean when σ is estimated from the sample, and is the basis of t-tests and t-based confidence intervals.

```formula
t = (x̄ − μ) / (s / √n)   follows t with ν = n − 1 degrees of freedom (normal population)
```
| df | t₀.₀₂₅ (two-sided 95%) |
|---|---|
| 2 | 4.303 |
| 5 | 2.571 |
| 9 | 2.262 |
| 10 | 2.228 |
| 20 | 2.086 |
| 30 | 2.042 |
| ∞ | 1.960 |

Derived by W. S. Gosset ("Student") in 1908 at Guinness, for small brewing samples ([[Gosset, Guinness and the t-Test (1908)]]). As the df grow, t approaches the standard normal.

## Relationships

- **is part of**: [[Probability Distributions]]
- **was developed / popularized by**: [[William Sealy Gosset (-Student-)]]
- **is related to**: [[Confidence Interval]], [[Degrees of Freedom (df)]], [[Mean (Arithmetic Average)]], [[One-Sample t-Test]], [[Paired t-Test]], [[Sampling Distribution]], [[Test Statistic & Critical Value]], [[Two-Sample t-Test]]
- **requires (prerequisite)**: [[Degrees of Freedom (df)]], [[Normal Distribution]]
- **was influenced by**: [[William Sealy Gosset (-Student-)]]
- **is used by**: [[Confidence Interval]], [[One-Sample t-Test]], [[Two-Sample t-Test]]
- **is a prerequisite for**: [[Confidence Interval]], [[One-Sample t-Test]]
- **is illustrated by**: [[Gosset, Guinness and the t-Test (1908)]]
