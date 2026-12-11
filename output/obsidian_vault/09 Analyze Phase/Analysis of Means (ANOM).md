---
id: analysis_of_means
type: Statistical Test
domain: "Analyze Phase"
aliases: ["ANOM", "analysis of means"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
---
# Analysis of Means (ANOM)

> A graphical alternative to ANOVA, developed by Ellis Ott, that compares each group mean with the overall mean using decision limits (like a control chart), showing directly which groups are significantly above or below average.

```formula
Decision limits:  x̿ ± h_{α; k, df} · s_p · √((k − 1)/(k·n))     (balanced case)
```
**Why it is useful:** managers can read it like a control chart. Points outside the decision lines are groups that differ from the overall mean. ANOVA only says "at least one differs". There are versions for proportions (binomial ANOM) and rates (Poisson ANOM).

**Example:** comparing complaint rates across 8 branches. ANOM flags branch 5 above the upper decision line and branch 2 below the lower one. Visit branch 2 to learn what it does well.

<!-- ============================================= GOF, NORMALITY, CONTINGENCY -->

## Relationships

- **is part of**: [[Analysis of Variance (ANOVA)]]
- **is an alternative to**: [[One-Way ANOVA]]
- **is related to**: [[Control Chart]], [[p Chart (Proportion Defective)]]
- **is used in**: [[Analyze Phase]]
