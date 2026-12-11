---
id: post_hoc_tests
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Tukey HSD", "Fisher LSD", "Dunnett test", "Games-Howell", "pairwise comparisons"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze, phase/improve]
---
# Post-Hoc Multiple Comparison Tests

> Procedures used after a significant ANOVA to determine which group means differ while controlling the overall error rate: Tukey's HSD (all pairs), Fisher's LSD (unprotected, liberal), Dunnett (each vs a control), Bonferroni and Games-Howell (unequal variances).

| Method | Use when | Error control |
|---|---|---|
| **Tukey HSD** | All pairwise comparisons, equal variances | Family-wise (exact for balanced designs) |
| **Fisher LSD** | Few comparisons, after a significant F | Per-comparison (liberal) |
| **Dunnett** | Each treatment vs one control | Family-wise; more power than Tukey for this purpose |
| **Bonferroni** | A few planned comparisons | Conservative |
| **Games-Howell** | Unequal variances / sizes | Family-wise |
| **Hsu's MCB** | Identify the best group | Family-wise |

**Output:** confidence intervals for the differences (an interval excluding 0 means a significant difference) or a "grouping letters" table (means sharing a letter do not differ significantly). See the Tukey output in the [[One-Way ANOVA]] example.

## Relationships

- **is part of**: [[Analysis of Variance (ANOVA)]]
- **uses**: [[Multiple Comparisons Problem]]
- **is related to**: [[Multiple Comparisons Problem]], [[One-Way ANOVA]], [[Welch's ANOVA]]
- **requires (prerequisite)**: [[Multiple Comparisons Problem]], [[One-Way ANOVA]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is used by**: [[One-Way ANOVA]]
