---
id: one_way_anova
type: Statistical Test
domain: "Analyze Phase"
aliases: ["ANOVA", "one-way analysis of variance", "single-factor ANOVA"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.B.5 · IASSC 3.4"
---
# One-Way ANOVA

> Tests whether the means of three or more groups (levels of one factor) are equal by comparing the variation between group means with the variation within groups, F = MS_between/MS_within. It is followed by post-hoc tests to find which groups differ.

```formula
SS_total = SS_between + SS_within
SS_between = Σ nⱼ (x̄ⱼ − x̄)²     SS_within = Σ Σ (xᵢⱼ − x̄ⱼ)²
F = [SS_between/(k − 1)] / [SS_within/(N − k)]
```
**Assumptions:** independent observations; approximately normal residuals; equal variances (check with [[Levene's Test (Brown-Forsythe)|Levene]]; if they differ, use [[Welch's ANOVA|Welch's ANOVA]]).

**Why not several t-tests?** With 4 groups there are 6 pairwise tests, and the false-alarm risk balloons to about 26% ([[Multiple Comparisons Problem]]). ANOVA tests all the means at once at α.

**Effect size:** η² = SS_between/SS_total (the share of the variation explained by the factor).


> [!example] Computed worked example: One-way ANOVA with Tukey comparisons on a real dataset (PlantGrowth)

> **Real published data:** dried plant weights under a control and two treatments, 10 plants each (Dobson, 1983; distributed with R as `datasets::PlantGrowth`). The same logic applies to comparing 3+ machines, suppliers or methods.
>
> | Group | n | Mean | s |
> | :--- | ---: | ---: | ---: |
> | ctrl | 10 | 5.032 | 0.583 |
> | trt1 | 10 | 4.661 | 0.794 |
> | trt2 | 10 | 5.526 | 0.443 |
>
> | Source | SS | df | MS | F | p |
> | :--- | ---: | ---: | ---: | ---: | ---: |
> | Between groups (treatment) | 3.7663 | 2 | 1.8832 | **4.846** | **0.0159** |
> | Within groups (error) | 10.4921 | 27 | 0.3886 |  |  |
> | Total | 14.2584 | 29 |  |  |  |
>
> η² = SS_between / SS_total = 0.264 · Levene p = 0.3412 (variances OK) · Shapiro-Wilk on residuals p = 0.4379 (normality OK).
>
> **Tukey HSD pairwise comparisons** (family-wise α = 0.05):
>
> | Group 1 | Group 2 | Mean diff | p-adj | Lower | Upper | Significant |
> | :--- | :--- | ---: | ---: | ---: | ---: | :--- |
> | ctrl | trt1 | −0.371 | 0.3909 | −1.062 | 0.320 | no |
> | ctrl | trt2 | 0.494 | 0.1980 | −0.197 | 1.185 | no |
> | trt1 | trt2 | 0.865 | 0.0120 | 0.174 | 1.556 | **yes** |
>
> **Conclusion:** the means differ (p = 0.0159), but only **trt2 vs trt1** is significant after Tukey adjustment. Neither treatment differs significantly from the control.
>
> ![[one_way_anova_plants_30.svg]]


## Relationships

- **is part of**: [[Analysis of Variance (ANOVA)]]
- **uses**: [[ANOVA Table]], [[F Distribution]], [[Post-Hoc Multiple Comparison Tests]]
- **extends / generalizes**: [[Two-Sample t-Test]]
- **is an alternative to**: [[Analysis of Means (ANOM)]], [[Kruskal-Wallis Test]], [[Welch's ANOVA]]
- **was developed / popularized by**: [[Sir Ronald A. Fisher]]
- **requires (prerequisite)**: [[F Distribution]], [[Two-Sample t-Test]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is related to**: [[ANOVA Table]], [[Bartlett's Test]], [[Box Plot (Box-and-Whisker)]], [[F Distribution]], [[Post-Hoc Multiple Comparison Tests]], [[Two-Sample t-Test]], [[Variance]]
- **is used by**: [[Completely Randomized Design (CRD)]], [[Variance Components Analysis]]
- **is a prerequisite for**: [[Design of Experiments (DOE)]], [[Levene's Test (Brown-Forsythe)]], [[Post-Hoc Multiple Comparison Tests]], [[Two-Way ANOVA]]
- **is extended by**: [[MANOVA (Multivariate Analysis of Variance)]], [[Two-Way ANOVA]]
