---
id: chi_square_distribution
type: Distribution
domain: "Statistics & Probability"
aliases: ["Chi-squared", "chi square", "χ²"]
tags: [lssbb/Distribution, domain/statistics]
---
# Chi-Square (χ²) Distribution

> The distribution of a sum of squared independent standard normal variables, indexed by degrees of freedom. It is right-skewed, with mean = df and variance = 2df, and is used for variance tests and confidence intervals, goodness-of-fit and contingency-table tests.

```formula
(n − 1)s² / σ² ~ χ²(n − 1)    (normal population)
CI for σ²:  [ (n−1)s² / χ²_{α/2, upper},  (n−1)s² / χ²_{α/2, lower} ]
```
**Example:** n = 20 and s = 0.8 give a 95% CI for σ of √(19 × 0.64 / 32.852) to √(19 × 0.64 / 8.907), that is **0.61 to 1.17**. Even with 20 points, σ is uncertain by roughly −25% to +45%.

## Relationships

- **is part of**: [[Probability Distributions]]
- **is related to**: [[Chi-Square Goodness-of-Fit Test]], [[Chi-Square Test of Independence]], [[Degrees of Freedom (df)]], [[One-Sample Variance (χ²) Test]], [[Sampling Distribution]]
- **requires (prerequisite)**: [[Degrees of Freedom (df)]], [[Normal Distribution]]
- **is a prerequisite for**: [[Chi-Square Goodness-of-Fit Test]], [[Chi-Square Test of Independence]], [[F Distribution]]
- **is used by**: [[Chi-Square Goodness-of-Fit Test]], [[Chi-Square Test of Independence]], [[One-Sample Variance (χ²) Test]]
