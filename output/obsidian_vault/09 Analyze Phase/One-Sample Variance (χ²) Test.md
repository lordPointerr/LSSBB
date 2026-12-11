---
id: one_sample_variance_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Chi-square test for variance", "1 variance test"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.B.4 · IASSC 3.4"
---
# One-Sample Variance (χ²) Test

> Tests whether a population variance (or standard deviation) equals a specified value using χ² = (n − 1)s²/σ₀² with n − 1 degrees of freedom. It is very sensitive to non-normality.

```formula
χ² = (n − 1) s² / σ₀²,   df = n − 1
```
**Example:** the requirement is σ ≤ 0.5. A sample of n = 21 gives s = 0.62. Test H₀: σ² ≤ 0.25 vs H₁: σ² > 0.25.
- χ² = 20 × 0.3844/0.25 = 30.75.
- The critical value χ²₀.₀₅,₂₀ = 31.41, and p = 0.059.
- Fail to reject at α = 0.05. But s is 24% above target and the evidence is borderline, so collect more data or improve anyway.

**Caution:** with non-normal data this test is unreliable. Use a bootstrap interval or Levene-type comparisons.

## Relationships

- **is part of**: [[Tests for Variances]]
- **uses**: [[Chi-Square (χ²) Distribution]]
- **is used in**: [[Analyze Phase]]
- **is related to**: [[Chi-Square (χ²) Distribution]]
