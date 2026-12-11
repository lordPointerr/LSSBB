---
id: hypergeometric_distribution
type: Distribution
domain: "Statistics & Probability"
aliases: ["Hypergeometric"]
tags: [lssbb/Distribution, domain/statistics]
---
# Hypergeometric Distribution

> The distribution of the number of defectives in a sample of n drawn without replacement from a finite lot of N containing D defectives. It is the exact model for acceptance sampling from small lots.

```formula
P(X = k) = C(D, k) · C(N − D, n − k) / C(N, n)        μ = n·D/N
```
**Example:** a lot of N = 50 contains D = 5 defectives, and n = 10 are sampled. P(0 defectives in the sample) = C(45,10)/C(50,10) = **0.311**. The binomial approximation (p = 0.1) gives 0.9¹⁰ = 0.349, which is noticeably off because the sample is 20% of the lot. When n/N < about 0.1, the binomial approximation is fine.

## Relationships

- **is part of**: [[Probability Distributions]]
- **is an alternative to**: [[Binomial Distribution]]
- **is related to**: [[Acceptance Sampling (acceptance_sampling)]], [[Operating Characteristic (OC) Curve]], [[Permutations & Combinations]]
- **is used by**: [[Acceptance Sampling (acceptance_sampling)]], [[Fisher's Exact Test]]
