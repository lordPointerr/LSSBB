---
id: dpmo
type: Metric
domain: "Measure Phase"
aliases: ["DPMO", "PPM opportunities", "defects per million"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/control]
bok: "IASSC 1.2 · ASQ CSSBB V.F"
---
# Defects per Million Opportunities (DPMO)

> Defects per opportunity scaled to one million, DPMO = DPO × 1,000,000. It is the standard Six Sigma measure for comparing processes of different complexity and converting performance to a sigma level (3.4 DPMO = 6σ).

```formula
DPMO = D ÷ (U × O) × 10⁶
```
**Example:** the boards above: DPMO = 0.00625 × 10⁶ = **6,250**, roughly a **4.0σ** process (6,210 DPMO = 4σ).

**DPMO vs PPM:** PPM usually refers to defective *units* per million. DPMO refers to defects per million *opportunities*. They are equal only if each unit has one opportunity.

## Relationships

- **is part of**: [[Defect, Yield & Sigma Metrics]]
- **uses**: [[Defects per Opportunity (DPO)]], [[Opportunity (for a Defect)]]
- **is related to**: [[Defect]], [[Defects per Unit (DPU)]], [[Opportunity (for a Defect)]], [[Sigma Conversion Table (DPMO ↔ σ)]], [[Sigma Level (Process Sigma)]]
- **requires (prerequisite)**: [[Defects per Opportunity (DPO)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Capability for Attribute Data]], [[DFSS Design Scorecard]], [[Sigma Level (Process Sigma)]]
- **is a prerequisite for**: [[Sigma Level (Process Sigma)]]
- **follows**: [[Defects per Opportunity (DPO)]]
- **is illustrated by**: [[Motorola Creates Six Sigma (1986–1992)]]
