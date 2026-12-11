---
id: dpo
type: Metric
domain: "Measure Phase"
aliases: ["DPO"]
tags: [lssbb/Metric, domain/measure, phase/measure]
---
# Defects per Opportunity (DPO)

> The proportion of defect opportunities that resulted in a defect, DPO = defects ÷ (units × opportunities per unit). It normalizes for product complexity.

```formula
DPO = D ÷ (U × O)
```
**Example:** 125 defects on 500 boards with 40 solder-joint opportunities each gives DPO = 125 ÷ 20,000 = **0.00625**.

## Relationships

- **is part of**: [[Defect, Yield & Sigma Metrics]]
- **uses**: [[Opportunity (for a Defect)]]
- **is followed by**: [[Defects per Million Opportunities (DPMO)]]
- **requires (prerequisite)**: [[Defect]], [[Opportunity (for a Defect)]]
- **is used in**: [[Measure Phase]]
- **is related to**: [[Defects per Unit (DPU)]], [[Opportunity (for a Defect)]]
- **is used by**: [[Defects per Million Opportunities (DPMO)]]
- **is a prerequisite for**: [[Defects per Million Opportunities (DPMO)]]
