---
id: kruskal_wallis_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Kruskal Wallis", "H test", "rank ANOVA"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
---
# Kruskal-Wallis Test

> The nonparametric equivalent of one-way ANOVA. It ranks all observations from three or more independent groups and tests whether the mean ranks differ, using H ≈ χ² with k − 1 degrees of freedom.

```formula
H = [12 / (N(N + 1))] · Σ (Rⱼ² / nⱼ) − 3(N + 1)
```
It is more powerful than Mood's median test for most distributions, but sensitive to outliers' ranks less than ANOVA is to their values. Follow up a significant result with pairwise Mann-Whitney tests (with a multiplicity correction) or Dunn's test.

## Relationships

- **is part of**: [[Nonparametric Tests]]
- **is an alternative to**: [[Mood's Median Test]], [[One-Way ANOVA]]
- **requires (prerequisite)**: [[Mann-Whitney U Test]]
- **is used in**: [[Analyze Phase]]
