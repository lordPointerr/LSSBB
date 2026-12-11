---
id: nonlinear_regression
type: Tool
domain: "Analyze Phase"
aliases: ["Quadratic regression", "polynomial regression", "curvilinear regression", "nonlinear model"]
tags: [lssbb/Tool, domain/analyze, phase/analyze]
bok: "IASSC 4.2"
---
# Polynomial & Nonlinear Regression

> Modelling curved relationships, either with polynomial terms (quadratic, cubic), which are still linear in the parameters, or with intrinsically nonlinear models (exponential, power, logistic growth) fitted iteratively. Transformations can sometimes linearize the relationship.

### Quadratic model and optimum
```formula
ŷ = b₀ + b₁x + b₂x²      stationary point: x* = −b₁ / (2b₂)   (maximum if b₂ < 0)
```
**Example:** yield vs reaction temperature: ŷ = −120 + 2.4x − 0.008x². The optimum is x* = 2.4/0.016 = **150 °C**, with a predicted yield of −120 + 360 − 180 = **60%**.

### Intrinsically nonlinear examples
Exponential decay y = a·e^(−kt) (sensor drift, cooling) · power law y = a·x^b · Michaelis-Menten · logistic growth. They are fitted by iterative least squares (Gauss-Newton), which needs good starting values.

**Cautions:** polynomials behave wildly outside the data range, so don't extrapolate. Keep the order low (quadratic is usually enough). For several Xs with curvature, use [[Response Surface Methodology (RSM)]].

## Relationships

- **is part of**: [[Correlation & Regression]]
- **extends / generalizes**: [[Simple Linear Regression]]
- **is related to**: [[Data Transformation]], [[Response Surface Methodology (RSM)]]
- **is used in**: [[Analyze Phase]]
- **is used by**: [[Response Surface Methodology (RSM)]]
- **is a prerequisite for**: [[Response Surface Methodology (RSM)]]
