---
id: two_proportion_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["2-proportion test", "two proportions z test", "difference of proportions"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.B.4 · IASSC 3.5"
---
# Two-Proportion Test

> Tests whether two independent proportions (defect rates, conversion rates, mortality rates) differ, using a pooled-proportion Z statistic or, for small counts, Fisher's exact test.

```formula
p̄ = (x₁ + x₂)/(n₁ + n₂)        Z = (p̂₁ − p̂₂) / √( p̄(1 − p̄)(1/n₁ + 1/n₂) )
CI for p₁ − p₂: (p̂₁ − p̂₂) ± z√( p̂₁q̂₁/n₁ + p̂₂q̂₂/n₂ )
```
A 2×2 [[Chi-Square Test of Independence|χ² test]] gives the same result (χ² = Z²).


> [!example] Computed worked example: Two-proportion test on real data: Semmelweis's two clinics (1841–1846)

> **Real historical data** (births and maternal deaths, Vienna General Hospital, as commonly tabulated from Semmelweis's 1861 book):
>
> | Year | 1st clinic births | Deaths | Rate | 2nd clinic births | Deaths | Rate |
> | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
> | 1841 | 3036 | 237 | 7.8% | 2442 | 86 | 3.5% |
> | 1842 | 3287 | 518 | 15.8% | 2659 | 202 | 7.6% |
> | 1843 | 3060 | 274 | 9.0% | 2739 | 164 | 6.0% |
> | 1844 | 3157 | 260 | 8.2% | 2956 | 68 | 2.3% |
> | 1845 | 3492 | 241 | 6.9% | 3241 | 66 | 2.0% |
> | 1846 | 4010 | 459 | 11.4% | 3754 | 105 | 2.8% |
> | **Total** | 20,042 | 1,989 | **9.92%** | 17,791 | 691 | **3.88%** |
>
> | Analysis | Result |
> | :--- | ---: |
> | H₀: p₁ = p₂ vs H₁: p₁ ≠ p₂ | two-proportion z-test |
> | Pooled proportion p̄ | (1,989 + 691) / (20,042 + 17,791) = 0.07084 |
> | z = (p̂₁ − p̂₂) / √(p̄(1 − p̄)(1/n₁ + 1/n₂)) | **22.86** |
> | p-value | **< 0.0001** (χ² = 522.4 = z²) |
> | Difference and 95% CI | 6.04 points [5.54, 6.54] |
> | Relative risk p₁ / p₂ | **2.56×** |
>
> The difference is overwhelmingly significant (z ≈ 23) **and** huge in practical terms: mothers in the physicians' clinic died at about 2.6 times the rate. The statistics were clear long before the medical establishment accepted the cause.
>
> ![[two_proportion_semmelweis_29.svg]]


## Relationships

- **is part of**: [[Tests for Proportions & Counts]]
- **is an alternative to**: [[Fisher's Exact Test]]
- **is related to**: [[Chi-Square Test of Independence]], [[Semmelweis and Hand-Washing (Vienna, 1847)]]
- **requires (prerequisite)**: [[Binomial Distribution]], [[Hypothesis Testing]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is illustrated by**: [[Example Project 2- Reducing Invoice Errors (Transactional DMAIC)]], [[John Snow and the Broad Street Pump (London, 1854)]], [[Semmelweis and Hand-Washing (Vienna, 1847)]], [[WHO Surgical Safety Checklist (2008–2009)]]
