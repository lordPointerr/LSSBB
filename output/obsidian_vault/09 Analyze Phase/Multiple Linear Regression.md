---
id: multiple_linear_regression
type: Tool
domain: "Analyze Phase"
aliases: ["Multiple regression", "MLR", "multivariable regression"]
tags: [lssbb/Tool, domain/analyze, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.A.2 · IASSC 4.2"
---
# Multiple Linear Regression

> Modelling a continuous response as a linear function of two or more predictors, Y = β₀ + β₁X₁ + … + βₖXₖ + ε. It estimates each X's effect while holding the others constant, and tests overall and individual significance.

### Output to read
1. **Overall F-test (ANOVA):** is any predictor useful?
2. **Coefficient t-tests:** which Xs matter, *given the others in the model*?
3. **Coefficients:** the effect of a one-unit change in Xⱼ **holding the other Xs constant**.
4. **R², adjusted R², predicted R², s.**
5. **VIFs** for [[Multicollinearity]].
6. **Residual diagnostics.**

### Special terms
- **Categorical predictors** as dummy (0/1) variables, for example shift B = 1 vs A = 0.
- **Interactions** (X₁·X₂): the effect of X₁ depends on X₂.
- **Quadratic terms** (X²) for curvature. These are still "linear" regression, because the model is linear in the coefficients.

### Observational data vs DOE
Regression on happenstance data suffers from correlated Xs, a limited range and confounding. A [[Design of Experiments (DOE)|designed experiment]] gives orthogonal, causal estimates.


> [!example] Computed worked example: Multiple regression: what drives delivery time?

> Forty delivery routes: time (min) vs distance (km), number of stops and a traffic index (illustrative data, seed 1806).
>
> **Full model:**
>
> | Term | Coefficient | SE | t | p | VIF |
> | :--- | ---: | ---: | ---: | ---: | ---: |
> | Intercept | 8.748 | 3.225 | 2.71 | 0.0102 |  |
> | Distance (km) | 1.558 | 0.106 | 14.75 | < 0.0001 | 2.12 |
> | Number of stops | 3.904 | 0.268 | 14.57 | < 0.0001 | 1.05 |
> | Traffic index | 0.233 | 0.603 | 0.39 | 0.7016 | 2.15 |
>
> R² = 0.953 · adjusted R² = 0.949 · predicted R² (PRESS) = 0.941 · s = 3.99 min · F = 242.1, p < 0.0001
>
> **Model reduction:** the traffic index is not significant (p = 0.7016), and it is partly correlated with distance (VIF 2.15). Removing it gives:
>
> **Time = 9.80 + 1.588·Distance + 3.882·Stops**, with adjusted R² = 0.950 (vs 0.949).
>
> **Interpretation:** holding stops constant, each km adds about 1.59 min. Each stop adds about 3.9 min, holding distance constant. Route design (fewer stops) is a powerful lever. All VIFs are below 5, so multicollinearity is not a concern.
>
> ![[multiple_regression_37.svg]]
> *Residual diagnostics of the reduced model: roughly normal, constant spread, no curvature.*


## Relationships

- **is part of**: [[Correlation & Regression]]
- **extends / generalizes**: [[Simple Linear Regression]]
- **uses**: [[Method of Least Squares]], [[Model Selection & Reduction]], [[Residual Analysis]]
- **is related to**: [[ANOVA Table]], [[Coefficient of Determination (R²)]], [[Design of Experiments (DOE)]], [[F Distribution]], [[Method of Least Squares]], [[Model Selection & Reduction]], [[Multicollinearity]], [[Simple Linear Regression]]
- **requires (prerequisite)**: [[Residual Analysis]], [[Simple Linear Regression]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
