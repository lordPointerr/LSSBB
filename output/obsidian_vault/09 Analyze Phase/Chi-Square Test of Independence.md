---
id: chi_square_test_of_independence
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Chi-square test of association", "contingency table test", "χ² test"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.B.7 · IASSC 3.5"
---
# Chi-Square Test of Independence

> Tests whether two categorical variables are associated, using an r × c contingency table of counts. It compares observed counts with those expected under independence: χ² = Σ(O − E)²/E with (r − 1)(c − 1) degrees of freedom.

```formula
Eᵢⱼ = (row total × column total) / grand total
χ² = Σ (Oᵢⱼ − Eᵢⱼ)² / Eᵢⱼ,    df = (r − 1)(c − 1)
```
**Uses:** is defect type associated with shift? Does the complaint category depend on the region? Is pass/fail associated with the supplier?

**After a significant result,** examine the **cell contributions** (O − E)²/E or the standardized residuals to see *which* cells drive the association.

**Assumptions:** independent observations; expected counts ≥ 5 in most cells (otherwise combine categories or use an exact test).


> [!example] Computed worked example: Chi-square test of independence: is the defect type related to the shift?

> Observed counts, with expected counts under independence in brackets [E = row total × column total ÷ N]:
>
> |  | Scratch | Dent | Stain | Total |
> | :--- | ---: | ---: | ---: | ---: |
> | Shift A | 45 (37.1) | 12 (23.1) | 23 (19.7) | 80 |
> | Shift B | 52 (46.4) | 28 (28.9) | 20 (24.6) | 100 |
> | Shift C | 33 (46.4) | 41 (28.9) | 26 (24.6) | 100 |
> | Total | 130 | 81 | 69 | 280 |
>
> χ² = **18.14**, df = (3 − 1)(3 − 1) = 4, **p = 0.0012**. Defect type and shift are **associated**.
>
> Which cells drive it? Cell contributions (O − E)²/E, and adjusted standardized residuals (|r| > 2 is notable):
>
> |  | Scratch | Dent | Stain |
> | :--- | ---: | ---: | ---: |
> | Shift A | 1.66 (2.08) | 5.37 (−3.25) | 0.55 (1.01) |
> | Shift B | 0.67 (1.39) | 0.03 (−0.26) | 0.87 (−1.34) |
> | Shift C | 3.88 (−3.36) | 5.04 (3.32) | 0.07 (0.39) |
>
> **Finding:** Shift C has far more **dents** than expected (the largest residual) and Shift A fewer. Investigate handling or equipment specific to shift C, such as a different forklift team or a different rack. Next step: go to the gemba with the data.
>
> ![[chi_square_independence_33.svg]]


## Relationships

- **is part of**: [[Goodness-of-Fit, Normality & Contingency Tables]]
- **uses**: [[Chi-Square (χ²) Distribution]], [[Contingency Table (Cross-Tabulation)]]
- **requires (prerequisite)**: [[Chi-Square (χ²) Distribution]], [[Contingency Table (Cross-Tabulation)]], [[Hypothesis Testing]]
- **is used in**: [[Analyze Phase]]
- **is related to**: [[Chi-Square (χ²) Distribution]], [[Chi-Square Goodness-of-Fit Test]], [[Conditional Probability]], [[Contingency Table (Cross-Tabulation)]], [[Discrete (Attribute) Data]], [[Semmelweis and Hand-Washing (Vienna, 1847)]], [[Two-Proportion Test]]
- **is an alternative to**: [[Fisher's Exact Test]]
- **is used by**: [[Mood's Median Test]]
- **is illustrated by**: [[Example Project 2- Reducing Invoice Errors (Transactional DMAIC)]]
