---
id: laney_p_prime_chart
type: Chart
domain: "Control Phase"
aliases: ["Laney p prime", "Laney u prime", "p' chart", "overdispersion chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
---
# Laney p′ / u′ Charts (Overdispersion)

> Modified p and u charts (Laney, 2002) that widen the binomial or Poisson limits by the observed between-subgroup variation (σ_z). They avoid the flood of false alarms that standard attribute charts give when subgroup sizes are very large and the data are overdispersed.

```formula
zᵢ = (pᵢ − p̄)/σ_pᵢ,  σ_pᵢ = √(p̄(1 − p̄)/nᵢ);   σ_z = MR̄(z)/1.128
Limits: p̄ ± 3 · σ_pᵢ · σ_z
```
### Why it is needed
With subgroups of tens of thousands (for example website conversions per day, hospital admissions), the binomial σ becomes tiny, and normal day-to-day variation in the true p puts most points "out of control". Laney's method combines the within-subgroup (binomial) variation with the observed between-subgroup variation, much as an I-MR chart would.

- σ_z ≈ 1: no overdispersion, the same as a p chart.
- σ_z > 1: the limits widen accordingly.

## Relationships

- **is part of**: [[Control Charts for Attribute Data]]
- **extends / generalizes**: [[p Chart (Proportion Defective)]], [[u Chart (Defects per Unit)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is related to**: [[p Chart (Proportion Defective)]], [[u Chart (Defects per Unit)]]
