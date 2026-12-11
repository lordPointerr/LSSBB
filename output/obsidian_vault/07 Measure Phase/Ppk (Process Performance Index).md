---
id: ppk
type: Metric
domain: "Measure Phase"
aliases: ["Ppk", "process performance index"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/control]
bok: "ASQ CSSBB V.F.2"
---
# Ppk (Process Performance Index)

> Actual long-term performance, Ppk = min[(USL − x̄) ÷ 3s_overall, (x̄ − LSL) ÷ 3s_overall]. It reflects what the customer actually received over the study period, including centring and all sources of variation.

```formula
Ppk = min( (USL − x̄) / (3 s_overall),  (x̄ − LSL) / (3 s_overall) )
```
- Ppk ≤ Pp, and usually Ppk ≤ Cpk.
- **Cpk vs Ppk:** Cpk says what the process *could* do if between-subgroup shifts were eliminated. Ppk says what it *did* do. A big gap means stability problems: fix the special causes and drift.
- Often requested in PPAP and supplier initial studies (Ppk ≥ 1.67).

## Relationships

- **is part of**: [[Process Capability & Performance]]
- **measures**: [[Process Capability]]
- **is related to**: [[1.5 Sigma Shift]], [[Pp (Process Performance Ratio)]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]]
- **requires (prerequisite)**: [[Cpk (Process Capability Index)]], [[Pp (Process Performance Ratio)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Conducting a Capability Study]], [[Process Capability]]
- **contrasts with**: [[Cpk (Process Capability Index)]]
- **is illustrated by**: [[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]]
