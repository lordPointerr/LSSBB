---
id: ndc
type: Metric
domain: "Measure Phase"
aliases: ["NDC", "distinct categories", "discrimination ratio"]
tags: [lssbb/Metric, domain/measure, phase/measure]
---
# Number of Distinct Categories (ndc)

> The number of non-overlapping groups (with roughly 97% confidence) into which a measurement system can divide the process variation, ndc = 1.41 × σ_part ÷ σ_GRR, truncated. It should be at least 5.

```formula
ndc = √2 × (σ_part / σ_GRR) ≈ 1.41 × (PV / GRR)
```
| ndc | Meaning |
|---|---|
| 1 | Cannot distinguish one part from another; useless for process control |
| 2 | Can only sort into two groups ("high/low"), like attribute data |
| 3–4 | Coarse distinctions only |
| ≥ 5 | Adequate for process control and improvement |

**Example:** σ_part = 0.050 mm and σ_GRR = 0.012 mm give ndc = 1.41 × 4.17 = 5.9, so **ndc = 5** (acceptable).

## Relationships

- **is part of**: [[Measurement System Analysis]]
- **uses**: [[Gage Repeatability & Reproducibility (GR&R)]]
- **is related to**: [[Gage Repeatability & Reproducibility (GR&R)]], [[MSA Acceptance Criteria]], [[Resolution & Discrimination (Rule of Ten)]]
- **is used in**: [[Measure Phase]]
