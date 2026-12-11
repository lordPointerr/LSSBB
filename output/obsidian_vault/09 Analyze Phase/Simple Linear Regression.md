---
id: simple_linear_regression
type: Tool
domain: "Analyze Phase"
aliases: ["Linear regression", "regression line", "line of best fit", "OLS"]
tags: [lssbb/Tool, domain/analyze, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.A.2 · IASSC 4.1"
---
# Simple Linear Regression

> Fitting a straight line ŷ = b₀ + b₁x to paired data by least squares, to quantify how a continuous response Y changes with one predictor X, test whether the slope differs from zero, and predict Y with stated uncertainty.

```formula
Model: Y = β₀ + β₁X + ε,   ε ~ N(0, σ²) independent
b₁ = Sxy / Sxx = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)²       b₀ = ȳ − b₁x̄
s = √( SSE / (n − 2) )        t(b₁) = b₁ / SE(b₁),   SE(b₁) = s / √Sxx
```
### Reading the output
- **Slope b₁:** the change in Y per unit increase in X. This is the effect size in natural units.
- **p-value of the slope:** is the relationship statistically significant?
- **R²:** the share of the variation explained. **s:** the typical prediction error (in Y units).
- **Residual plots:** are the assumptions OK? ([[Residual Analysis]])

### Assumptions (LINE)
**L**inear relationship · **I**ndependent errors · **N**ormal errors · **E**qual variance of the errors.

### Pitfalls
Extrapolating beyond the range of X; treating correlation as causation; fitting a line to curved data (use [[Polynomial & Nonlinear Regression|polynomial terms]]); influential outliers ([[Outliers, Leverage & Influence (Regression)]]).


> [!example] Computed worked example: Correlation and simple linear regression: coating thickness vs line speed

> Twenty production runs: line speed X (m/min) and average coating thickness Y (µm), illustrative data (seed 1805).
>
> | Statistic | Value |
> | :--- | ---: |
> | Pearson r | −0.960 |
> | Test of ρ = 0: t = r√(n−2)/√(1−r²) | −14.63, p < 0.0001 |
> | **Fitted line** | **Ŷ = 51.304 + (−0.5710)·X** |
> | Slope b₁ ± SE (t, p) | −0.5710 ± 0.0390 (t = −14.63, p < 0.0001) |
> | Intercept b₀ ± SE | 51.304 ± 0.801 |
> | R² = SSR/SST | 189.61 / 205.56 = **0.922** (= r²) |
> | s (standard error of regression) | 0.941 µm |
> | ANOVA F (1, 18) | 214.0, p < 0.0001 |
> | 95% CI for the mean thickness at X = 25 | [36.42, 37.64] |
> | 95% prediction interval for one run at X = 25 | [34.96, 39.10] |
> | Residual normality (Shapiro-Wilk) | p = 0.2748 |
> | Durbin-Watson (≈ 2 means no autocorrelation) | 1.89 |
>
> **Interpretation:** each extra m/min of line speed reduces thickness by about **0.57 µm**. Speed explains 92% of the run-to-run variation. To keep individual runs above a 34 µm minimum, use the **prediction** interval, not the confidence interval. The residual checks support the model.
>
> ![[correlation_regression_36.svg]]


## Relationships

- **is part of**: [[Correlation & Regression]]
- **uses**: [[Coefficient of Determination (R²)]], [[Method of Least Squares]], [[Residual Analysis]]
- **is related to**: [[Bivariate Normal Distribution]], [[Confidence vs Prediction Intervals (Regression)]], [[Correlation (Pearson r)]], [[Logistic Regression]], [[Method of Least Squares]], [[Multiple Linear Regression]], [[Scatter Diagram]], [[Y = f(X) (Transfer Function)]]
- **requires (prerequisite)**: [[Correlation (Pearson r)]], [[Method of Least Squares]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is used by**: [[Linearity]]
- **is a prerequisite for**: [[Logistic Regression]], [[Multiple Linear Regression]], [[Residual Analysis]]
- **is extended by**: [[Multiple Linear Regression]], [[Polynomial & Nonlinear Regression]]
- **is illustrated by**: [[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]]
