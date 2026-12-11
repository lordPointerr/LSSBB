---
id: msa_acceptance_criteria
type: Concept
domain: "Measure Phase"
aliases: ["GR&R criteria", "10-30 rule", "MSA acceptance", "%GRR guidelines"]
tags: [lssbb/Concept, domain/measure]
---
# MSA Acceptance Criteria

> Commonly used (AIAG) guidelines for judging a measurement system: %GR&R (study variation or tolerance) under 10% acceptable, 10–30% possibly acceptable depending on the application, over 30% unacceptable; %Contribution under 1% / 1–9% / over 9%; number of distinct categories ≥ 5.

| Metric | Acceptable | Marginal (conditional) | Unacceptable |
|---|---|---|---|
| %Study Var or %Tolerance | < 10% | 10–30% | > 30% |
| %Contribution (variance) | < 1% | 1–9% | > 9% |
| ndc | ≥ 5 | 2–4 (gross control only) | 1 (cannot distinguish parts) |
| Attribute effectiveness (vs standard) | ≥ 90% | 80–90% | < 80% |
| Kappa | ≥ 0.9 (excellent) / ≥ 0.75 (good) | 0.40–0.75 | < 0.40 |

**Notes**
- 10% of study variation corresponds to 1% of variance (contribution), and 30% to 9%, because variances are squares of standard deviations.
- "Marginal" acceptance depends on the importance of the characteristic, the cost of a better gage, and how the data will be used.
- Bias, linearity and stability should not be statistically significant, or should be small relative to tolerance.

## Relationships

- **is part of**: [[Measurement System Analysis]]
- **is related to**: [[AIAG MSA Reference Manual]], [[Attribute Agreement Analysis]], [[Gage Repeatability & Reproducibility (GR&R)]], [[Number of Distinct Categories (ndc)]]
