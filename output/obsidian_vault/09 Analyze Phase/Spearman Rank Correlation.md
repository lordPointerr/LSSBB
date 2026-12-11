---
id: spearman_rank_correlation
type: Metric
domain: "Analyze Phase"
aliases: ["Spearman's rho", "rank correlation", "rs"]
tags: [lssbb/Metric, domain/analyze, phase/analyze]
---
# Spearman Rank Correlation

> A nonparametric correlation coefficient computed on the ranks of the data. It measures the strength of a monotonic (consistently increasing or decreasing, not necessarily linear) relationship and is robust to outliers and suitable for ordinal data.

```formula
r_s = 1 − 6 Σ dᵢ² / ( n(n² − 1) )        (dᵢ = difference in ranks; no ties)
```
**Example:** ranking 8 suppliers by audit score and by complaint rate. If the rankings are almost reversed, r_s ≈ −0.9, meaning a strong monotonic negative association, even if the relationship is curved.

Use it for ordinal survey data, skewed data with outliers, and monotonic but non-linear relationships. Kendall's τ is a related rank measure.

<!-- ========================================================== REGRESSION -->

## Relationships

- **is part of**: [[Correlation & Regression]]
- **is an alternative to**: [[Correlation (Pearson r)]]
- **is related to**: [[Correlation (Pearson r)]], [[Nonparametric Tests (Overview)]]
- **is used in**: [[Analyze Phase]]
