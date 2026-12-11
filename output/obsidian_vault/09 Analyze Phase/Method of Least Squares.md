---
id: least_squares_method
type: Concept
domain: "Analyze Phase"
aliases: ["Ordinary least squares", "OLS", "normal equations"]
tags: [lssbb/Concept, domain/analyze]
---
# Method of Least Squares

> The estimation method that chooses regression coefficients to minimize the sum of squared residuals, SSE = Σ(yᵢ − ŷᵢ)². In matrix form b = (XᵀX)⁻¹Xᵀy. Under the Gauss-Markov conditions it gives the best linear unbiased estimates.

```formula
minimize  SSE = Σ (yᵢ − b₀ − b₁x₁ᵢ − … − bₖxₖᵢ)²       ⇒   b = (XᵀX)⁻¹ Xᵀ y
```
- Published by Legendre (1805) and developed by Gauss.
- **Gauss-Markov theorem:** if the errors have mean zero, constant variance and are uncorrelated, OLS gives the minimum-variance linear unbiased estimators (BLUE). Normality is needed only for exact t and F inference.
- Squaring gives large errors heavy weight, so **outliers have a strong pull**. Robust regression methods reduce this.

## Relationships

- **is part of**: [[Correlation & Regression]]
- **is related to**: [[Multiple Linear Regression]], [[Outliers, Leverage & Influence (Regression)]], [[Simple Linear Regression]]
- **is used by**: [[Multiple Linear Regression]], [[Simple Linear Regression]]
- **is a prerequisite for**: [[Simple Linear Regression]]
