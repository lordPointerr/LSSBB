---
id: variance_components
type: Tool
domain: "Analyze Phase"
aliases: ["Components of variance", "nested ANOVA", "random effects ANOVA", "VCA"]
tags: [lssbb/Tool, domain/analyze, phase/analyze]
---
# Variance Components Analysis

> Estimating how much of the total variance comes from each hierarchical source (for example lot, batch within lot, unit within batch, measurement) using random-effects or nested ANOVA. Effort can then be focused where most of the variance lives.

```formula
σ²_total = σ²_lot + σ²_batch(lot) + σ²_unit(batch) + σ²_measurement
(estimated from the expected mean squares of a nested random-effects ANOVA)
```
### Example: coating weight (illustrative results)
| Source | Variance | % of total |
|---|---|---|
| Supplier lot | 5.5 | 55% |
| Batch within lot | 2.5 | 25% |
| Panel within batch | 1.5 | 15% |
| Measurement | 0.5 | 5% |
| **Total** | **10.0** | 100% |

**Conclusion:** working on panel-to-panel uniformity can remove at most 15% of the variance. Lot-to-lot variation from the supplier is the big lever, so pursue supplier capability and incoming specifications.

[[Gage Repeatability & Reproducibility (GR&R)|Gage R&R]] is a special case: total = part + operator + interaction + repeatability.

## Relationships

- **is part of**: [[Patterns of Variation]]
- **uses**: [[One-Way ANOVA]], [[Variance]]
- **is related to**: [[Gage Repeatability & Reproducibility (GR&R)]], [[Multi-Vari Analysis]], [[Nested Gage R&R (Destructive Testing)]], [[Variance]]
- **is used in**: [[Analyze Phase]]
- **is used by**: [[Gage Repeatability & Reproducibility (GR&R)]], [[Nested Gage R&R (Destructive Testing)]]
- **is a prerequisite for**: [[Gage Repeatability & Reproducibility (GR&R)]]
