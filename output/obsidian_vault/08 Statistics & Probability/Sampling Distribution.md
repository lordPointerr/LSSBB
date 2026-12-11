---
id: sampling_distribution
type: Concept
domain: "Statistics & Probability"
aliases: ["Sampling distribution of the mean"]
tags: [lssbb/Concept, domain/statistics]
---
# Sampling Distribution

> The probability distribution of a statistic (such as x̄, p̂ or s²) over all possible samples of a given size. Its spread (the standard error) quantifies how much the statistic varies from sample to sample, and it is the foundation of confidence intervals and hypothesis tests.

| Statistic | Sampling distribution (assumptions) |
|---|---|
| x̄ (σ known) | N(μ, σ²/n): normal population or large n |
| (x̄ − μ)/(s/√n) | t with n − 1 df (normal population) |
| p̂ | ≈ N(p, p(1 − p)/n) when np, n(1 − p) ≥ 5–10 |
| (n − 1)s²/σ² | χ² with n − 1 df (normal population) |
| s₁²/s₂² | F with (n₁ − 1, n₂ − 1) df |

**Thought experiment:** draw 1,000 different samples of n = 25 from the process, compute x̄ for each, and plot the 1,000 means. That histogram *is* the sampling distribution.

## Relationships

- **is part of**: [[Sampling Distributions & the Central Limit Theorem]]
- **is related to**: [[Central Limit Theorem (CLT)]], [[Chi-Square (χ²) Distribution]], [[Standard Error (SE)]], [[Student's t Distribution]]
- **requires (prerequisite)**: [[Population vs Sample (Parameter vs Statistic)]], [[Probability Distributions (Overview)]]
- **is used by**: [[Central Limit Theorem (CLT)]]
- **is a prerequisite for**: [[Central Limit Theorem (CLT)]], [[Hypothesis Testing]], [[Standard Error (SE)]]
