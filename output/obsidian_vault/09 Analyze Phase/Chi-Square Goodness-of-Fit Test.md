---
id: chi_square_goodness_of_fit
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Goodness of fit", "chi-square GOF", "χ² GOF"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.B.6 · IASSC 3.5"
---
# Chi-Square Goodness-of-Fit Test

> Tests whether observed category frequencies match the frequencies expected under a hypothesized distribution (uniform, a specified mix, Poisson…), using χ² = Σ(O − E)²/E with k − 1 − m degrees of freedom.

```formula
χ² = Σ (Oᵢ − Eᵢ)² / Eᵢ,   df = k − 1 − (number of parameters estimated from the data)
```
**Rule of thumb:** expected counts Eᵢ ≥ 5 (combine sparse categories).

**Uses:** are defects uniformly distributed across days of the week or across cavities? Do arrivals follow a Poisson distribution? Does the defect mix match the historical proportions?


> [!example] Computed worked example: Chi-square goodness-of-fit: are defects spread evenly across weekdays?

> Defects logged over 4 weeks by day of the week (140 defects). H₀: defects are equally likely on every day (expected 28 per day).
>
> | Day | Observed O | Expected E | (O − E)²/E |
> | :--- | ---: | ---: | ---: |
> | Mon | 38 | 28.0 | 3.57 |
> | Tue | 22 | 28.0 | 1.29 |
> | Wed | 21 | 28.0 | 1.75 |
> | Thu | 24 | 28.0 | 0.57 |
> | Fri | 35 | 28.0 | 1.75 |
> | **Total** | 140 | 140 | **8.93** |
>
> χ² = **8.93** with df = 5 − 1 = 4; critical value χ²₀.₀₅,₄ = 9.49; **p = 0.0629**. p = 0.0629 ≥ α = 0.05 → **fail to reject H₀** (not statistically significant). Monday and Friday look high, but with this sample the pattern could still be chance. Collect more weeks before acting, or test a specific prior hypothesis, such as start-of-week setups.
>
> ![[chi_square_gof_32.svg]]


## Relationships

- **is part of**: [[Goodness-of-Fit, Normality & Contingency Tables]]
- **uses**: [[Chi-Square (χ²) Distribution]]
- **is related to**: [[Chi-Square (χ²) Distribution]], [[Chi-Square Test of Independence]], [[Normality Tests]]
- **requires (prerequisite)**: [[Chi-Square (χ²) Distribution]], [[Hypothesis Testing]]
- **is used in**: [[Analyze Phase]]
