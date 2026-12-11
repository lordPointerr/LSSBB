---
id: lognormal_distribution
type: Distribution
domain: "Statistics & Probability"
aliases: ["Log-normal", "lognormal"]
tags: [lssbb/Distribution, domain/statistics]
---
# Lognormal Distribution

> The distribution of a positive variable whose natural logarithm is normally distributed. It is right-skewed and arises from multiplicative effects; it models repair times, cycle times, particle sizes and some failure times.

```formula
ln X ~ N(μ, σ²)        median = e^μ        mean = e^(μ + σ²/2)
```
**Example:** ln(repair time in hours) ~ N(1.0, 0.5²). The median repair time is e¹ = 2.72 h, and the mean is e^(1.125) = 3.08 h. The 95th percentile is e^(1 + 1.645 × 0.5) = **6.19 h**, which is what a service-level agreement should be based on, not the mean.

**Tip:** log-transforming lognormal data makes them normal, so normal methods apply on the log scale ([[Box-Cox Transformation|Box-Cox λ = 0]]).

## Relationships

- **is part of**: [[Probability Distributions]]
- **is related to**: [[Box-Cox Transformation]], [[Capability for Non-Normal Data]], [[Skewness]]
- **is used by**: [[Capability for Non-Normal Data]]
