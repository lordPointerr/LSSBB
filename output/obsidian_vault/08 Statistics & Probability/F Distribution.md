---
id: f_distribution
type: Distribution
domain: "Statistics & Probability"
aliases: ["F", "Fisher-Snedecor distribution", "F ratio"]
tags: [lssbb/Distribution, domain/statistics]
---
# F Distribution

> The distribution of the ratio of two independent chi-square variables, each divided by its degrees of freedom. It has two df parameters (numerator and denominator) and is used to compare variances, in ANOVA and in regression significance tests.

```formula
F = (s₁²/σ₁²) / (s₂²/σ₂²)  ~ F(n₁ − 1, n₂ − 1)
ANOVA: F = MS_between / MS_within  ~ F(k − 1, N − k) under H₀
```
It is named in honour of R. A. Fisher (by George Snedecor). It is always ≥ 0 and right-skewed. A large F means the variation between groups is large compared with the variation within them.

## Relationships

- **is part of**: [[Probability Distributions]]
- **was developed / popularized by**: [[Sir Ronald A. Fisher]]
- **is related to**: [[ANOVA Table]], [[Degrees of Freedom (df)]], [[F-Test for Two Variances]], [[Multiple Linear Regression]], [[One-Way ANOVA]]
- **requires (prerequisite)**: [[Chi-Square (χ²) Distribution]]
- **is used by**: [[F-Test for Two Variances]], [[One-Way ANOVA]]
- **is a prerequisite for**: [[F-Test for Two Variances]], [[One-Way ANOVA]]
