---
id: mann_whitney_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Mann-Whitney", "Wilcoxon rank-sum test", "U test"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.B.8 · IASSC 3.5"
---
# Mann-Whitney U Test

> A nonparametric test comparing two independent groups by ranking all observations together and testing whether one group tends to have larger values. It is often interpreted as a test of equal medians when the distributions have similar shapes.

```formula
U₁ = R₁ − n₁(n₁ + 1)/2       (R₁ = sum of ranks of group 1);  large samples: Z = (U − n₁n₂/2) / √(n₁n₂(n₁ + n₂ + 1)/12)
```
**Uses:** comparing skewed cycle times or waiting times between two sites; before vs after with independent samples; ordinal ratings from two groups. See the computed comparison in [[Nonparametric Tests (Overview)]].

## Relationships

- **is part of**: [[Nonparametric Tests]]
- **is an alternative to**: [[Mood's Median Test]], [[Two-Sample t-Test]]
- **requires (prerequisite)**: [[Nonparametric Tests (Overview)]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is a prerequisite for**: [[Kruskal-Wallis Test]]
- **is illustrated by**: [[Example Project 3- Reducing Emergency Department Waiting (Healthcare Lean Six Sigma)]]
