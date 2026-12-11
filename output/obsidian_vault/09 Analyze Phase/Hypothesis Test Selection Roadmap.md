---
id: test_selection_roadmap
type: Tool
domain: "Analyze Phase"
aliases: ["Which test to use", "test selection flowchart", "hypothesis testing roadmap"]
tags: [lssbb/Tool, domain/analyze, phase/analyze]
bok: "IASSC 3.3–3.5"
---
# Hypothesis Test Selection Roadmap

> A decision guide for choosing the right test from the type of Y (continuous or attribute), the type and number of Xs or groups, pairing, and assumptions (normality, equal variances), covering means, medians, variances, proportions, counts and relationships.

### Continuous Y
| Question | Normal / parametric | Non-normal / nonparametric |
|---|---|---|
| 1 mean vs target | [[One-Sample t-Test|1-sample t]] (σ known: [[One-Sample Z-Test|Z]]) | [[One-Sample Sign Test|Sign test]], [[Wilcoxon Signed-Rank Test|1-sample Wilcoxon]] |
| 2 independent groups: centre | [[Two-Sample t-Test|2-sample t]] (Welch if variances are unequal) | [[Mann-Whitney U Test|Mann-Whitney]], [[Mood's Median Test|Mood's median]] |
| 2 paired measurements | [[Paired t-Test|Paired t]] | Wilcoxon signed-rank on the differences, sign test |
| > 2 groups: centre | [[One-Way ANOVA|One-way ANOVA]] ([[Welch's ANOVA|Welch]] if variances are unequal) | [[Kruskal-Wallis Test|Kruskal-Wallis]], Mood's median |
| > 2 groups, blocked | Two-way ANOVA / randomized block | [[Friedman Test|Friedman]] |
| 2+ factors | [[Two-Way ANOVA|Two-way / general ANOVA]], DOE | (transform, or GLM) |
| 1 variance vs target | [[One-Sample Variance (χ²) Test|χ² variance test]] | Bootstrap |
| 2 variances | [[F-Test for Two Variances|F test]] | [[Levene's Test (Brown-Forsythe)|Levene]] / Brown-Forsythe |
| > 2 variances | [[Bartlett's Test|Bartlett]] | Levene |
| Relationship with continuous X | [[Correlation (Pearson r)|Correlation]], [[Simple Linear Regression|regression]] | [[Spearman Rank Correlation|Spearman]] |
| Distribution shape | – | [[Anderson-Darling Test|Anderson-Darling]], [[Shapiro-Wilk Test|Shapiro-Wilk]] |

### Attribute Y
| Question | Test |
|---|---|
| 1 proportion vs target | [[One-Proportion Test|1-proportion]] (exact binomial) |
| 2 proportions | [[Two-Proportion Test|2-proportion]] ([[Fisher's Exact Test|Fisher's exact]] for small counts) |
| > 2 proportions / categorical X and Y | [[Chi-Square Test of Independence|χ² test of independence]] |
| Counts / rates | [[Poisson Rate Test (1- and 2-Sample)|Poisson rate tests]] |
| Observed vs expected distribution | [[Chi-Square Goodness-of-Fit Test|χ² goodness-of-fit]] |
| Binary Y vs continuous X | [[Logistic Regression|Logistic regression]] |

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **is related to**: [[Assumptions of Statistical Tests]], [[Control Chart Selection]], [[Data Types (Continuous vs Discrete)]], [[Hypothesis Testing]], [[Nonparametric Tests (Overview)]]
- **is used in**: [[Analyze Phase]]
- **is used by**: [[Hypothesis Testing]]
