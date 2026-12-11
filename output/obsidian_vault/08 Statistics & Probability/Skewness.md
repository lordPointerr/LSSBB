---
id: skewness
type: Metric
domain: "Statistics & Probability"
aliases: ["Skew", "asymmetry"]
tags: [lssbb/Metric, domain/statistics, phase/measure]
---
# Skewness

> A measure of a distribution's asymmetry. Positive (right) skew has a long upper tail and mean > median; negative (left) skew has a long lower tail. Many time-based and bounded process characteristics are right-skewed.

```formula
g₁ = [n / ((n − 1)(n − 2))] · Σ ((xᵢ − x̄)/s)³        (normal ≈ 0)
```
- Right-skewed examples: cycle times, waiting times, repair times, impurity levels, flatness, runout.
- Left-skewed examples: strength near a material maximum, test scores with a ceiling.
- Rough guide: |g₁| < 0.5 is fairly symmetric; 0.5–1 moderately skewed; > 1 highly skewed (these are guidelines, not tests).

**Consequence:** normal-based capability and limits misstate the tail probabilities. Use [[Capability for Non-Normal Data]] methods or [[Data Transformation|transformations]].

## Relationships

- **is part of**: [[Descriptive Statistics]]
- **is related to**: [[Capability for Non-Normal Data]], [[Kurtosis]], [[Lognormal Distribution]], [[Median]]
- **is used in**: [[Measure Phase]]
