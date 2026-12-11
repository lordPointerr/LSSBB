---
id: poisson_distribution
type: Distribution
domain: "Statistics & Probability"
aliases: ["Poisson"]
tags: [lssbb/Distribution, domain/statistics]
bok: "ASQ CSSBB V.E.2"
---
# Poisson Distribution

> The distribution of the number of events occurring in a fixed interval of time, space or opportunity when events occur independently at a constant average rate λ. P(X = k) = e^(−λ)λ^k / k!, with mean = variance = λ.

```formula
P(X = k) = e^(−λ) · λᵏ / k!        μ = σ² = λ
```
**Uses:** defects per unit ([[Defects per Unit (DPU)|DPU]], [[c Chart (Count of Defects)|c]] and [[u Chart (Defects per Unit)|u]] charts), customer arrivals per hour, calls per minute, accidents per month, typos per page.

**Key facts**
- Mean = variance. If the observed variance ≫ the mean, the data are **overdispersed** (clustering, mixtures), so c/u chart limits are too tight (see the [[Laney p′ - u′ Charts (Overdispersion)|Laney]] approach).
- P(0) = e^(−λ) is the basis of the yield formula Y = e^(−DPU).
- The time between Poisson events is [[Exponential Distribution|exponential]].

**Example:** a weld line averages λ = 1.8 defects per car body. P(0 defects) = e^(−1.8) = 0.165. P(≥ 4 defects) = 1 − P(0..3) = 1 − (0.165 + 0.298 + 0.268 + 0.161) = **0.109**.

## Relationships

- **is part of**: [[Probability Distributions]]
- **is related to**: [[Defects per Unit (DPU)]], [[Discrete (Attribute) Data]], [[Exponential Distribution]], [[Poisson Rate Test (1- and 2-Sample)]], [[Probability Distributions (Overview)]], [[c Chart (Count of Defects)]], [[u Chart (Defects per Unit)]]
- **requires (prerequisite)**: [[Probability Basics]]
- **is used by**: [[Poisson Rate Test (1- and 2-Sample)]], [[c Chart (Count of Defects)]], [[u Chart (Defects per Unit)]]
- **is a prerequisite for**: [[c Chart (Count of Defects)]]
