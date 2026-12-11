---
id: sigma_level
type: Metric
domain: "Foundations & Philosophy"
aliases: ["Sigma level", "process sigma", "Z-score of a process", "short-term sigma"]
tags: [lssbb/Metric, domain/foundations, phase/measure, phase/control]
bok: "IASSC 1.2 · ASQ CSSBB V.F"
---
# Sigma Level (Process Sigma)

> A process performance scale that expresses the defect rate as the number of standard deviations (Z) between the process mean and the nearest specification limit. By convention it includes a 1.5σ shift, so 6σ = 3.4 DPMO, 5σ = 233, 4σ = 6,210 and 3σ = 66,807.

### Definition
The sigma level is the **Z value of a process** reported in short-term terms:

```formula
Z_LT = Φ⁻¹(1 − DPO)         (long-term Z from the observed defect rate)
Sigma level (Z_ST) = Z_LT + 1.5
```
Φ⁻¹ is the inverse standard normal cumulative distribution function ([[Standard Normal Distribution & Z-Scores]]). The +1.5 converts long-term observed performance into the short-term capability convention ([[1.5 Sigma Shift]]).

### Reference values (with the 1.5σ shift)
| Sigma level | DPMO | Yield |
|---|---|---|
| 1 | 691,462 | 30.9% |
| 2 | 308,538 | 69.1% |
| 3 | 66,807 | 93.32% |
| 4 | 6,210 | 99.379% |
| 5 | 233 | 99.9767% |
| 6 | 3.4 | 99.99966% |

See the computed [[Sigma Conversion Table (DPMO ↔ σ)]] for a finer table.

### Worked example
An accounts-payable process handles 25,000 invoices, each with 5 CTQ fields (opportunities), and 230 field errors are found.

- DPO = 230 ÷ (25,000 × 5) = 0.00184, so DPMO = 1,840.
- Z_LT = Φ⁻¹(1 − 0.00184) ≈ 2.90.
- Sigma level ≈ 2.90 + 1.5 = **4.4σ**.

### Using it well
- Sigma level is a **communication** metric for comparing unlike processes. To *manage* a process, use the natural metric (DPU, % defective, Cpk, cycle time).
- Always state whether the shift was applied, and whether the data are short-term or long-term.
- For continuous data, the equivalent short-term measure is 3 × [[Cpk (Process Capability Index)|Cpk]] (a Cpk of 2.0 is 6σ short-term).

## Relationships

- **is part of**: [[Six Sigma & Lean Fundamentals]]
- **measures**: [[Process Capability]]
- **uses**: [[1.5 Sigma Shift]], [[Defects per Million Opportunities (DPMO)]], [[Standard Normal Distribution & Z-Scores]]
- **is related to**: [[1.5 Sigma Shift]], [[Capability for Attribute Data]], [[Cpk (Process Capability Index)]], [[Defects per Million Opportunities (DPMO)]], [[Mumbai's Dabbawalas]], [[Process Capability]], [[Rolled Throughput Yield (RTY)]], [[Sigma Conversion Table (DPMO ↔ σ)]], [[Standard Normal Distribution & Z-Scores]], [[Z-Bench (Benchmark Z)]]
- **requires (prerequisite)**: [[1.5 Sigma Shift]], [[Defects per Million Opportunities (DPMO)]], [[Standard Normal Distribution & Z-Scores]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Six Sigma]]
- **is illustrated by**: [[Motorola Creates Six Sigma (1986–1992)]]
