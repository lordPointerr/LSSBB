---
id: levenes_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Levene test", "Brown-Forsythe test", "robust variance test"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.B.8 · IASSC 3.5"
---
# Levene's Test (Brown-Forsythe)

> A robust test for equality of variances across two or more groups that performs an ANOVA on the absolute deviations of each observation from its group centre (median in the Brown-Forsythe variant). It works well for non-normal data.

**Procedure:** compute zᵢⱼ = |xᵢⱼ − median_j| for each observation (the Brown-Forsythe form), then run a one-way ANOVA on the z values. A significant F means the spreads differ.

**Uses:** checking the equal-variance assumption for ANOVA and pooled t-tests; confirming variance reduction ("did our project reduce variation?") without assuming normality. It is the default variance test in much software. See [[F-Test for Two Variances]] for the computed example.

<!-- ========================================================== PROPORTIONS -->

## Relationships

- **is part of**: [[Tests for Variances]]
- **is related to**: [[Assumptions of Statistical Tests]], [[Two-Sample t-Test]], [[Welch's ANOVA]]
- **requires (prerequisite)**: [[One-Way ANOVA]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is an alternative to**: [[Bartlett's Test]], [[F-Test for Two Variances]]
