---
id: pp
type: Metric
domain: "Measure Phase"
aliases: ["Pp", "process performance index"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/control]
bok: "ASQ CSSBB V.F.2"
---
# Pp (Process Performance Ratio)

> Potential long-term performance, Pp = (USL − LSL) ÷ 6σ_overall. It uses the overall (total) standard deviation, which includes shifts and drifts between subgroups.

```formula
Pp = (USL − LSL) / (6 s_overall),    s_overall = √( Σ(xᵢ − x̄)² / (N − 1) )
```
Pp ≈ Cp means there is little between-subgroup variation (a stable process). Pp ≪ Cp reveals shifts and drift over time: the process is unstable or has strong between-subgroup variation, so investigate before claiming capability.

## Relationships

- **is part of**: [[Process Capability & Performance]]
- **measures**: [[Process Capability]]
- **contrasts with**: [[Cp (Process Capability Ratio)]]
- **is related to**: [[1.5 Sigma Shift]], [[Cp (Process Capability Ratio)]], [[Ppk (Process Performance Index)]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]]
- **requires (prerequisite)**: [[Process Capability]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Process Capability]]
- **is a prerequisite for**: [[Ppk (Process Performance Index)]]
