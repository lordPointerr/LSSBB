---
id: bartletts_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Bartlett test"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.B.4"
---
# Bartlett's Test

> Tests the equality of variances across two or more groups, assuming normality. It is powerful for normal data but highly sensitive to departures from normality.

The statistic is approximately χ² with k − 1 degrees of freedom under H₀: σ₁² = σ₂² = … = σₖ². If a normality check fails, prefer [[Levene's Test (Brown-Forsythe)|Levene's test]]. A significant Bartlett test on skewed data may only reflect non-normality, not unequal spreads. See the computed comparison in [[F-Test for Two Variances]].

## Relationships

- **is part of**: [[Tests for Variances]]
- **is an alternative to**: [[Levene's Test (Brown-Forsythe)]]
- **is related to**: [[One-Way ANOVA]]
- **is used in**: [[Analyze Phase]]
