---
id: test_assumptions
type: Concept
domain: "Analyze Phase"
aliases: ["Test assumptions", "normality assumption", "equal variance assumption", "independence"]
tags: [lssbb/Concept, domain/analyze]
---
# Assumptions of Statistical Tests

> The conditions under which parametric tests give valid results: independence of observations (the most critical), approximate normality of the data or residuals, equal variances where required, random and representative sampling, an adequate measurement system and stability over time. It covers how to check them and what to do when they fail.

| Assumption | How to check | If violated |
|---|---|---|
| **Independence** | Study design; time-order plot; autocorrelation | Redesign; use paired, blocked or time-series methods. This is the most damaging violation |
| **Normality** (of data or residuals) | Normal probability plot, Anderson-Darling; less critical for means with n ≥ 30 per group (CLT) | Transform ([[Box-Cox Transformation]]), use nonparametric tests or bootstrap |
| **Equal variances** | [[Levene's Test (Brown-Forsythe)|Levene]], [[Bartlett's Test|Bartlett]], box plots | [[Two-Sample t-Test|Welch t-test]], [[Welch's ANOVA]], transform |
| **Random / representative sample** | Sampling plan | Re-sample; limit conclusions to the population actually sampled |
| **Stable process** | Control chart / run chart | Investigate special causes before inference |
| **Adequate measurement** | MSA | Fix the gage first |

**Robustness:** t-tests and ANOVA are fairly robust to moderate non-normality with balanced, reasonably large groups. They are **not** robust to dependence, or to unequal variances combined with unequal sample sizes.

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **is related to**: [[Hypothesis Test Selection Roadmap]], [[Levene's Test (Brown-Forsythe)]], [[Nonparametric Tests (Overview)]], [[Normality Tests]], [[Residual Analysis]], [[Runs Test]]
