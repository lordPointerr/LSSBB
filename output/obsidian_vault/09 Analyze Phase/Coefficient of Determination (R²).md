---
id: coefficient_of_determination
type: Metric
domain: "Analyze Phase"
aliases: ["R squared", "R²", "R-sq", "adjusted R squared", "predicted R squared"]
tags: [lssbb/Metric, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.A.2 · IASSC 4.1"
---
# Coefficient of Determination (R²)

> The proportion of the total variation in Y explained by the regression model, R² = SSR/SST = 1 − SSE/SST. In simple linear regression R² = r². Adjusted R² penalizes added predictors, and predicted R² estimates predictive power on new data.

```formula
R² = 1 − SSE/SST          R²_adj = 1 − (1 − R²)(n − 1)/(n − p − 1)          R²_pred = 1 − PRESS/SST
```
### Interpreting it
- R² = 0.81: 81% of the variation in Y is associated with the model's Xs, and 19% is unexplained (other Xs plus noise).
- A **high R² does not mean** the model is correct, causal, or good outside the data range. Adding any variable raises R², which is why adjusted R² exists.
- A **low R²** can still contain a significant and important X (a real effect amid lots of noise). Whether R² is "good enough" depends on the purpose: prediction needs high R², while identifying a driver may not.
- If predicted R² is much lower than R², the model is over-fitted.

## Relationships

- **is part of**: [[Correlation & Regression]]
- **is related to**: [[Correlation (Pearson r)]], [[Model Selection & Reduction]], [[Multiple Linear Regression]]
- **is used in**: [[Analyze Phase]]
- **is used by**: [[Simple Linear Regression]]
