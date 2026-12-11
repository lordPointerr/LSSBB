---
id: cp
type: Metric
domain: "Measure Phase"
aliases: ["Cp", "process potential index", "capability ratio"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/control]
bok: "ASQ CSSBB V.F.1 · IASSC 2.4"
---
# Cp (Process Capability Ratio)

> Potential short-term capability, Cp = (USL − LSL) ÷ 6σ_within. It compares the specification width with the natural process spread and ignores where the process is centred.

```formula
Cp = (USL − LSL) / (6 σ_within)          Capability ratio Cr = 1 / Cp
```
- Cp = 1: the process spread exactly fills the tolerance. Cp = 2: the spread uses half the tolerance (6σ short-term if centred).
- Cp shows the *best possible* Cpk if the process were perfectly centred. If Cp is good but Cpk is poor, **centre the process** (usually easy). If Cp itself is poor, **reduce the variation** (a DMAIC/DOE project).
- It is undefined for one-sided specifications.

**Example:** tolerance 0.10 mm, σ_within = 0.012 mm gives Cp = 0.10 ÷ 0.072 = **1.39**.

## Relationships

- **is part of**: [[Process Capability & Performance]]
- **measures**: [[Process Capability]]
- **uses**: [[Specification Limits (USL, LSL, Target)]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]]
- **contrasts with**: [[Cpk (Process Capability Index)]], [[Pp (Process Performance Ratio)]]
- **is related to**: [[Cpk (Process Capability Index)]], [[Impact of Measurement Error]], [[Pp (Process Performance Ratio)]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]]
- **requires (prerequisite)**: [[Process Capability]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Process Capability]]
- **is a prerequisite for**: [[Cpk (Process Capability Index)]]
