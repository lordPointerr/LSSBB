---
id: kappa_statistic
type: Metric
domain: "Measure Phase"
aliases: ["Cohen's kappa", "Fleiss' kappa", "kappa"]
tags: [lssbb/Metric, domain/measure, phase/measure]
---
# Kappa Statistic (Cohen's / Fleiss')

> A measure of agreement between raters for categorical data that corrects for agreement expected by chance, κ = (Po − Pe) ÷ (1 − Pe). 1 is perfect agreement and 0 is chance-level agreement.

```formula
κ = (Pₒ − Pₑ) / (1 − Pₑ)       Pₒ = observed agreement,  Pₑ = agreement expected by chance
```
**Hand example (two inspectors, 100 parts):** both pass 70, both fail 15, A pass and B fail 10, A fail and B pass 5.
- Pₒ = (70 + 15) ÷ 100 = 0.85.
- A passes 80%, B passes 75%, so Pₑ = 0.80 × 0.75 + 0.20 × 0.25 = 0.65.
- κ = (0.85 − 0.65) ÷ (1 − 0.65) = **0.57**.

85% raw agreement sounds good, but much of it is expected by chance, and kappa reveals only moderate agreement.

**Interpretation (Landis & Koch):** < 0 poor · 0–0.20 slight · 0.21–0.40 fair · 0.41–0.60 moderate · 0.61–0.80 substantial · 0.81–1.00 almost perfect. In MSA practice, κ ≥ 0.75 is usually considered good and ≥ 0.90 excellent.

**Cohen's κ** is for two raters, **Fleiss' κ** for more than two.

## Relationships

- **is part of**: [[Measurement System Analysis]]
- **is related to**: [[Attribute Agreement Analysis]], [[Conditional Probability]]
- **is used in**: [[Measure Phase]]
- **is used by**: [[Attribute Agreement Analysis]]
