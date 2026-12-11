---
id: binomial_distribution
type: Distribution
domain: "Statistics & Probability"
aliases: ["Binomial", "Bernoulli trials"]
tags: [lssbb/Distribution, domain/statistics]
bok: "ASQ CSSBB V.E.2"
---
# Binomial Distribution

> The distribution of the number of "successes" (for example defectives) in n independent trials, each with the same probability p. P(X = k) = C(n,k)·p^k(1 − p)^(n−k), with mean np and variance np(1 − p).

```formula
P(X = k) = C(n, k) · pᵏ · (1 − p)ⁿ⁻ᵏ       μ = np        σ² = np(1 − p)
```
**Conditions:** a fixed n; two outcomes per trial; constant p; independent trials (or sampling with replacement / a large population relative to n).

**Approximations:** normal, if np ≥ 5 and n(1 − p) ≥ 5 (some texts use 10). Poisson, if n is large and p is small (np moderate).

**Uses:** proportion defective, [[p Chart (Proportion Defective)|p charts]], acceptance sampling ([[Operating Characteristic (OC) Curve|OC curves]]), [[One-Proportion Test|proportion tests]], pass/fail reliability demonstration.


> [!example] Computed worked example: Binomial, Poisson and hypergeometric probabilities

> | Situation | Model | Result |
> | :--- | :--- | :--- |
> | Sample 20 parts from a process with 5% defective: P(0 defective) | Binomial(n = 20, p = 0.05) | 0.3585 |
> | … P(exactly 1) | Binomial | 0.3774 |
> | … P(2 or more) | 1 − P(0) − P(1) | 0.2642 |
> | Same, approximated by Poisson (λ = np = 1) | Poisson | P(0) = 0.3679, P(1) = 0.3679 |
> | Lot of N = 50 with D = 5 defectives; sample 10 without replacement: P(0) | Hypergeometric | 0.3106 |
> | … the same with a binomial approximation (p = 0.1) | Binomial | 0.3487 (too optimistic: the sample is 20% of the lot) |
> | n = 200, p = 0.1: P(X ≤ 15) | Exact binomial | 0.1431 |
> | … normal approximation with continuity correction | Φ((15 + 0.5 − 20) / 4.243) | 0.1444 |
> | … normal approximation without correction | Φ((15 − 20) / 4.243) | 0.1193 |
>
> **Takeaways:** with low defect rates, even samples of 20 usually show zero defectives, so attribute sampling has little power. The binomial approximation fails when the sample is a large fraction of the lot. Use the continuity correction for normal approximations.
>
> ![[discrete_distributions_20.svg]]


## Relationships

- **is part of**: [[Probability Distributions]]
- **is related to**: [[Defective]], [[Deming's Red Bead Experiment]], [[Discrete (Attribute) Data]], [[Geometric Distribution]], [[One-Proportion Test]], [[Permutations & Combinations]], [[Probability Distributions (Overview)]], [[np Chart (Number Defective)]], [[p Chart (Proportion Defective)]]
- **requires (prerequisite)**: [[Permutations & Combinations]], [[Probability Basics]]
- **is illustrated by**: [[Deming's Red Bead Experiment]]
- **is an alternative to**: [[Hypergeometric Distribution]]
- **is used by**: [[Acceptance Sampling (acceptance_sampling)]], [[One-Proportion Test]], [[One-Sample Sign Test]], [[Operating Characteristic (OC) Curve]], [[np Chart (Number Defective)]], [[p Chart (Proportion Defective)]]
- **is a prerequisite for**: [[Logistic Regression]], [[One-Proportion Test]], [[Two-Proportion Test]], [[p Chart (Proportion Defective)]]
