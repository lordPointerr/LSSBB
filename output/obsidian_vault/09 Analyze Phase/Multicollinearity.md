---
id: multicollinearity
type: Concept
domain: "Analyze Phase"
aliases: ["Collinearity", "VIF", "variance inflation factor"]
tags: [lssbb/Concept, domain/analyze]
bok: "IASSC 4.2"
---
# Multicollinearity

> High correlation among predictor variables in a regression. It inflates the standard errors of the coefficients, makes estimates unstable (even flipping their signs), and makes individual effects hard to separate. It is diagnosed with variance inflation factors (VIF).

```formula
VIFⱼ = 1 / (1 − Rⱼ²)        (Rⱼ² from regressing Xⱼ on all the other Xs)
```
| VIF | Interpretation |
|---|---|
| 1 | Uncorrelated with the other predictors |
| 1–5 | Moderate, usually acceptable |
| 5–10 | High: coefficients are unreliable |
| > 10 | Severe |

**Symptoms:** a significant overall F with no individually significant Xs; coefficients with "wrong" signs; big changes when a variable is added or removed.

**Remedies:** remove one of the correlated predictors, or combine them (an index, [[Principal Component Analysis (PCA)|PCA]]); centre the variables before forming interactions and squares; collect data over a wider, independent range; best of all, **run a DOE**, whose orthogonal design has VIF = 1 by construction.

## Relationships

- **is part of**: [[Correlation & Regression]]
- **is related to**: [[Design of Experiments (DOE)]], [[Multiple Linear Regression]], [[Principal Component Analysis (PCA)]]
