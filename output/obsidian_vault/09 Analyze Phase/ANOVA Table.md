---
id: anova_table
type: Concept
domain: "Analyze Phase"
aliases: ["Analysis of variance table", "sums of squares table", "mean squares"]
tags: [lssbb/Concept, domain/analyze]
---
# ANOVA Table

> The standard summary of an analysis of variance, listing for each source of variation its sum of squares (SS), degrees of freedom (df), mean square (MS = SS/df), F ratio and p-value. Reading and completing ANOVA tables is a core Black Belt skill.

| Source | SS | df | MS = SS/df | F | p |
|---|---|---|---|---|---|
| Factor (between) | SS_B | k − 1 | MS_B | MS_B/MS_W | from F(k − 1, N − k) |
| Error (within) | SS_W | N − k | MS_W | | |
| Total | SS_T | N − 1 | | | |

### Exam-style completion example
4 groups, N = 20, SS_B = 84, SS_T = 164.
- SS_W = 164 − 84 = 80.
- df: 3, 16, 19.
- MS_B = 28, MS_W = 5.
- **F = 5.6**, p ≈ 0.008: significant.
- η² = 84/164 = 51%.

MS_W estimates σ² (the pure error), so √MS_W = √5 = 2.24 is the pooled within-group standard deviation.

## Relationships

- **is part of**: [[Analysis of Variance (ANOVA)]]
- **is related to**: [[Degrees of Freedom (df)]], [[F Distribution]], [[Multiple Linear Regression]], [[One-Way ANOVA]], [[Two-Way ANOVA]]
- **is used by**: [[One-Way ANOVA]]
