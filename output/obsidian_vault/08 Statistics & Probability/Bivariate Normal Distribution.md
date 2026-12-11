---
id: bivariate_normal_distribution
type: Distribution
domain: "Statistics & Probability"
aliases: ["Bivariate normal", "joint normal distribution"]
tags: [lssbb/Distribution, domain/statistics]
bok: "ASQ CSSBB V.E.2"
---
# Bivariate Normal Distribution

> The joint normal distribution of two variables, defined by their means, standard deviations and correlation ρ. Its contours are ellipses, and the conditional mean of Y given X is a straight line, which is the theoretical basis of correlation and linear regression.

```formula
E[Y | X = x] = μ_Y + ρ (σ_Y/σ_X)(x − μ_X)          Var(Y | X) = σ_Y² (1 − ρ²)
```
- ρ = 0: circular or axis-aligned ellipses, and X and Y are independent (true for the normal case).
- |ρ| near 1: narrow ellipses, a strong linear relationship.
- The conditional mean line is exactly the regression line, and 1 − ρ² is the fraction of Y's variance left unexplained (R² = ρ²).
- The multivariate generalization underlies [[Hotelling T² Chart (Multivariate SPC)|Hotelling T²]] charts and [[Principal Component Analysis (PCA)|PCA]].

<!-- =================================================== SAMPLING DISTRIBUTIONS -->

## Relationships

- **is part of**: [[Probability Distributions]]
- **is related to**: [[Correlation (Pearson r)]], [[Hotelling T² Chart (Multivariate SPC)]], [[Simple Linear Regression]]
- **is used by**: [[Hotelling T² Chart (Multivariate SPC)]]
