---
id: point_estimate
type: Concept
domain: "Analyze Phase"
aliases: ["Estimator", "unbiased estimator", "MLE", "maximum likelihood"]
tags: [lssbb/Concept, domain/analyze]
bok: "ASQ CSSBB VI.B.3"
---
# Point Estimate & Estimator Properties

> A single value computed from a sample to estimate a population parameter (x̄ for μ, s² for σ², p̂ for p). Good estimators are unbiased, efficient (low variance) and consistent (converge with larger n).

| Property | Meaning | Example |
|---|---|---|
| **Unbiased** | Expected value equals the parameter | s² with n − 1 is unbiased for σ² (s itself is slightly biased, hence the c₄ correction) |
| **Efficient** | Smallest variance among unbiased estimators | The mean is more efficient than the median for normal data |
| **Consistent** | Converges to the parameter as n → ∞ | x̄ (law of large numbers) |
| **Robust** | Insensitive to outliers or assumption violations | Median, trimmed mean |

**Maximum likelihood estimation (MLE)** chooses the parameter values that make the observed data most probable. It is used to fit Weibull and other distributions and in logistic regression. A point estimate without a confidence interval hides its uncertainty, so always report both.

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **is related to**: [[Confidence Interval]], [[Population vs Sample (Parameter vs Statistic)]]
- **requires (prerequisite)**: [[Population vs Sample (Parameter vs Statistic)]]
- **is used by**: [[Confidence Interval]]
- **is a prerequisite for**: [[Confidence Interval]]
