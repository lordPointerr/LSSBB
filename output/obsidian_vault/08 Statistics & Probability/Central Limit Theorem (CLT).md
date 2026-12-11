---
id: central_limit_theorem
type: Concept
domain: "Statistics & Probability"
aliases: ["CLT", "central limit theorem"]
tags: [lssbb/Concept, domain/statistics]
bok: "ASQ CSSBB V.D.1 · IASSC 3.2"
---
# Central Limit Theorem (CLT)

> For independent samples of size n from any population with finite variance, the distribution of the sample mean approaches a normal distribution with mean μ and standard deviation σ/√n as n grows, regardless of the population's shape.

```formula
x̄ ~ approximately N( μ, σ²/n )   for large n
```
### Why it matters
- It justifies **X̄ charts** (averages are near-normal even when individuals are not), **t-tests and confidence intervals for means** with moderate n, and many approximations (binomial ≈ normal).
- **How large is large?** n ≥ 30 is a rule of thumb. Symmetric populations need far less (n of 4–5 is often fine); strongly skewed ones need more.
- It does **not** make the individual data normal. Capability for individuals still needs the right distribution.


> [!example] Computed worked example: Central limit theorem: averages of a skewed process become normal

> The population is exponential (μ = σ = 5.0, very right-skewed, like waiting times). For each sample size n, 20,000 samples are drawn and their means computed (seed 1810):
>
> | n | Mean of x̄ | SD of x̄ (simulated) | σ/√n (theory) | Skewness of x̄ |
> | ---: | ---: | ---: | ---: | ---: |
> | 1 | 5.019 | 5.018 | 5.000 | 2.19 |
> | 2 | 4.994 | 3.542 | 3.536 | 1.41 |
> | 5 | 4.981 | 2.228 | 2.236 | 0.85 |
> | 30 | 4.990 | 0.913 | 0.913 | 0.38 |
>
> The mean of x̄ stays at μ, its spread shrinks exactly as σ/√n, and its skewness fades (theoretical skewness = 2/√n). By n = 30 the normal curve (orange) fits well.
>
> ![[clt_simulation_21.svg]]
> *Histograms of 20,000 sample means; orange = normal curve N(μ, σ/√n).*


## Relationships

- **is part of**: [[Sampling Distributions & the Central Limit Theorem]]
- **uses**: [[Sampling Distribution]], [[Standard Error (SE)]]
- **is related to**: [[Confidence Interval]], [[Law of Large Numbers]], [[Mean (Arithmetic Average)]], [[Normal Distribution]], [[Sampling Distribution]], [[Standard Error (SE)]], [[X̄-R Chart (Average and Range Chart)]]
- **requires (prerequisite)**: [[Normal Distribution]], [[Sampling Distribution]]
- **is used by**: [[X̄-R Chart (Average and Range Chart)]]
- **is a prerequisite for**: [[X̄-R Chart (Average and Range Chart)]]
