---
id: test_statistic_critical_value
type: Concept
domain: "Analyze Phase"
aliases: ["Rejection region", "critical region", "test statistic"]
tags: [lssbb/Concept, domain/analyze]
---
# Test Statistic & Critical Value

> A test statistic standardizes the difference between the observed estimate and the hypothesized value (for example t = (x̄ − μ₀)/(s/√n)). The critical value is the cutoff from the reference distribution beyond which H₀ is rejected at level α. This is equivalent to the p-value approach.

```formula
Test statistic = (Estimate − Hypothesized value) / Standard error
Reject H₀ if |statistic| > critical value  (two-tailed),  e.g. |t| > t_{α/2, df}
```
| Test | Statistic | Reference distribution |
|---|---|---|
| Mean, σ known | Z = (x̄ − μ₀)/(σ/√n) | Standard normal |
| Mean, σ unknown | t = (x̄ − μ₀)/(s/√n) | t (n − 1) |
| Variance | χ² = (n − 1)s²/σ₀² | χ² (n − 1) |
| Two variances | F = s₁²/s₂² | F (n₁ − 1, n₂ − 1) |
| ANOVA | F = MS_between/MS_within | F (k − 1, N − k) |
| Proportion | Z = (p̂ − p₀)/√(p₀(1 − p₀)/n) | Standard normal (large n) |

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **is related to**: [[Standard Normal Distribution & Z-Scores]], [[Student's t Distribution]], [[p-Value]]
- **is a prerequisite for**: [[p-Value]]
