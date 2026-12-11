---
id: logistic_regression
type: Tool
domain: "Analyze Phase"
aliases: ["Binary logistic regression", "logit model", "odds ratio", "ordinal logistic", "nominal logistic"]
tags: [lssbb/Tool, domain/analyze, phase/analyze, phase/improve]
bok: "IASSC 4.2 · ASQ CSSBB VI.A"
---
# Logistic Regression

> Regression for a categorical response. Binary logistic regression models the log-odds of an event (defective, failure, churn) as a linear function of predictors, logit(p) = ln(p/(1 − p)) = β₀ + β₁x, fitted by maximum likelihood. Ordinal and nominal versions handle more categories.

```formula
p(x) = 1 / (1 + e^−(β₀ + β₁x))        Odds ratio for +1 unit of x = e^β₁
```
### Interpreting it
- **β₁ > 0:** the probability of the event increases with x. **e^β₁** is the multiplicative change in the odds per unit of x.
- Significance comes from Wald z-tests or likelihood-ratio (deviance) tests. Goodness of fit: Hosmer-Lemeshow, deviance, concordance.
- Predicted probabilities are bounded between 0 and 1, unlike a linear model on 0/1 data.

**Uses:** probability of a defective as a function of process settings; field-failure probability vs temperature or usage; customer churn vs service metrics; pass/fail DOE responses.


> [!example] Computed worked example: Logistic regression on real data: O-ring thermal distress vs launch temperature (Challenger)

> **Real data:** the 23 Space Shuttle launches before Challenger with recovered boosters. For each: launch temperature (°F), and whether any field-joint O-ring showed thermal distress (1 = yes), as commonly analysed following Dalal, Fowlkes & Hoadley (1989).
>
> **Raw pattern:** 4 of 4 launches below 65 °F had O-ring distress, vs 3 of 19 launches at 65 °F or above.
>
> | Logistic model: logit(p) = β₀ + β₁·T | Estimate |
> | :--- | ---: |
> | β₀ (intercept) | 15.043 |
> | β₁ (per °F) | −0.2322 (p = 0.0320) |
> | Odds ratio for a 10 °F *drop* | e^(10 × 0.2322) = **10.2×** higher odds of distress |
> | McFadden pseudo-R² | 0.281 |
>
> Predicted probability of O-ring thermal distress:
>
> | Launch temperature | P(distress) |
> | :--- | ---: |
> | 81 °F | 2.3% |
> | 70 °F | 23.0% |
> | 65 °F | 48.8% |
> | 60 °F | 75.3% |
> | 53 °F | 93.9% |
> | **36 °F (Challenger launch)** | **99.88%** |
>
> **Caveats:** 36 °F is far below every previous launch (53–81 °F), so this is a large extrapolation, and the model predicts distress, not catastrophic failure. But every reasonable model fitted to the **complete** data points the same way: the risk rises sharply as temperature falls. The charts discussed the night before showed only the flights *with* damage, which hid the pattern.
>
> ![[logistic_challenger_38.svg]]


## Relationships

- **is part of**: [[Correlation & Regression]]
- **is related to**: [[Discrete (Attribute) Data]], [[Simple Linear Regression]], [[Space Shuttle Challenger- O-Rings, Cold and Data (1986)]]
- **requires (prerequisite)**: [[Binomial Distribution]], [[Simple Linear Regression]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is an alternative to**: [[Discriminant Analysis]]
- **is illustrated by**: [[Space Shuttle Challenger- O-Rings, Cold and Data (1986)]]
