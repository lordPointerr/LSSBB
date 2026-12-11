---
id: effect_size
type: Metric
domain: "Analyze Phase"
aliases: ["Cohen's d", "eta squared", "standardized effect", "delta"]
tags: [lssbb/Metric, domain/analyze, phase/analyze, phase/improve]
---
# Effect Size

> The magnitude of a difference or relationship, expressed in natural units (Δ minutes, Δ%) or standardized (Cohen's d = Δ/σ; η² for ANOVA; R² for regression; odds ratios). It is essential for practical significance and power analysis.

```formula
Cohen's d = (μ₁ − μ₂) / σ_pooled          η² = SS_between / SS_total
```
| Cohen's d | Conventional label |
|---|---|
| 0.2 | Small |
| 0.5 | Medium |
| 0.8 | Large |

**Example:** mean weld strength 12.4 vs 11.6 kN with σ = 1.6 kN gives d = 0.5 (medium). In LSS, prefer **natural units** ("0.8 kN stronger, 7%"), because executives and engineers can judge whether that matters.

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **is related to**: [[Sample Size Determination]], [[Statistical Power (1 − β)]], [[Statistical vs Practical Significance]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is a prerequisite for**: [[Statistical Power (1 − β)]]
- **is used by**: [[Sample Size Determination]]
