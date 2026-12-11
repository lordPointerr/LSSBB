---
id: welch_anova
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Welch ANOVA", "unequal variances ANOVA"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
---
# Welch's ANOVA

> A version of one-way ANOVA that does not assume equal variances across groups. It weights groups by their precision and uses adjusted degrees of freedom. It is preferred when Levene's test indicates unequal spreads, especially with unequal group sizes.

It is the multi-group analogue of the Welch two-sample t-test. Pair it with **Games-Howell** post-hoc comparisons. Many statisticians recommend it as the default when the variances may differ, since it loses little power when they are in fact equal.

## Relationships

- **is part of**: [[Analysis of Variance (ANOVA)]]
- **is related to**: [[Levene's Test (Brown-Forsythe)]], [[Post-Hoc Multiple Comparison Tests]], [[Two-Sample t-Test]]
- **is used in**: [[Analyze Phase]]
- **is an alternative to**: [[One-Way ANOVA]]
