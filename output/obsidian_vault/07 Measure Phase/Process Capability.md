---
id: process_capability
type: Concept
domain: "Measure Phase"
aliases: ["Capability analysis", "capability study", "process performance"]
tags: [lssbb/Concept, domain/measure, phase/measure, phase/improve, phase/control]
bok: "ASQ CSSBB V.F · IASSC 2.4"
---
# Process Capability

> The ability of a stable process to produce output within specification limits, quantified by comparing the voice of the customer (specification width) with the voice of the process (natural variation). It is expressed as capability indices (Cp, Cpk, Pp, Ppk, Cpm), defect rates (PPM, DPMO) or Z-values.

### The indices at a glance
| Index | Formula | Uses σ | Centring considered? | Meaning |
|---|---|---|---|---|
| [[Cp (Process Capability Ratio)|Cp]] | (USL − LSL) / 6σ_w | within (short-term) | No | Potential capability |
| [[Cpk (Process Capability Index)|Cpk]] | min(USL − μ, μ − LSL) / 3σ_w | within | Yes | Actual short-term capability |
| [[Pp (Process Performance Ratio)|Pp]] | (USL − LSL) / 6σ_o | overall (long-term) | No | Potential performance |
| [[Ppk (Process Performance Index)|Ppk]] | min(USL − μ, μ − LSL) / 3σ_o | overall | Yes | Actual long-term performance |
| [[Cpm (Taguchi Capability Index)|Cpm]] | (USL − LSL) / 6√(σ² + (μ − T)²) | – | Distance from **target** | Taguchi-style capability |

### Index ↔ expected defect rate (normal, centred, two-sided)
| Cp = Cpk | Nonconforming PPM | Short-term "sigma" (3 × Cpk) |
|---|---|---|
| 0.67 | 45,500 | 2σ |
| 1.00 | 2,700 | 3σ |
| 1.33 | 63 | 4σ |
| 1.50 | 6.8 | 4.5σ |
| 1.67 | 0.57 | 5σ |
| 2.00 | 0.002 | 6σ |

### Common requirements
Many industries require Cpk ≥ 1.33 for ongoing production. Automotive PPAP has historically asked for Ppk ≥ 1.67 for initial process studies: Ppk between 1.33 and 1.67 may be acceptable, and below 1.33 is not.

### Rules
1. **Stability first.** Capability predicts the future only for an in-control process.
2. **Check the distribution.** Normal-based indices are wrong for skewed data ([[Capability for Non-Normal Data]]).
3. **Validate the gage** ([[Measurement System Analysis (MSA)|MSA]]).
4. **Use enough data:** at least 100 individual values (or 25 subgroups of 4–5), and report confidence intervals.
5. Report the **within vs overall** comparison ([[Within vs Overall Standard Deviation (Short- vs Long-Term)]]).

## Relationships

- **is part of**: [[Process Capability & Performance]]
- **requires (prerequisite)**: [[Measurement System Analysis (MSA)]], [[Normal Distribution]], [[Process Stability (Statistical Control)]], [[Specification Limits (USL, LSL, Target)]]
- **uses**: [[Cp (Process Capability Ratio)]], [[Cpk (Process Capability Index)]], [[Cpm (Taguchi Capability Index)]], [[Pp (Process Performance Ratio)]], [[Ppk (Process Performance Index)]], [[Z-Bench (Benchmark Z)]]
- **is related to**: [[Capability for Attribute Data]], [[Conducting a Capability Study]], [[Control Limits vs Specification Limits]], [[Design for Manufacturability (DFM)]], [[Histogram]], [[Process Stability (Statistical Control)]], [[Sigma Level (Process Sigma)]], [[Voice of the Process (VOP)]]
- **is used in**: [[Control Phase]], [[Improve Phase]], [[Measure Phase]]
- **is measured by**: [[Cp (Process Capability Ratio)]], [[Cpk (Process Capability Index)]], [[Cpm (Taguchi Capability Index)]], [[Pp (Process Performance Ratio)]], [[Ppk (Process Performance Index)]], [[Sigma Level (Process Sigma)]], [[Z-Bench (Benchmark Z)]]
- **is a prerequisite for**: [[Cp (Process Capability Ratio)]], [[Pp (Process Performance Ratio)]]
- **is used by**: [[DFSS Design Scorecard]], [[Statistical Tolerancing]], [[Tolerance Design (tolerance_design)]]
