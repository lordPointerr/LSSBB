---
id: cpk
type: Metric
domain: "Measure Phase"
aliases: ["Cpk", "Cpu", "Cpl", "process capability index"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/control]
bok: "ASQ CSSBB V.F.1 · IASSC 2.4"
---
# Cpk (Process Capability Index)

> Actual short-term capability, which accounts for both spread and centring: Cpk = min[(USL − μ) ÷ 3σ_within, (μ − LSL) ÷ 3σ_within]. It measures the distance from the mean to the nearest specification limit in units of 3σ.

```formula
Cpu = (USL − μ̂) / (3σ̂_w)      Cpl = (μ̂ − LSL) / (3σ̂_w)      Cpk = min(Cpu, Cpl)
Cpk = Cp (1 − k),   k = |m − μ| / ((USL − LSL)/2),   m = midpoint of the specs
Approx. 95% CI (Bissell):  Cpk ± 1.96 √( 1/(9n) + Cpk² / (2(n − 1)) )
```
### Interpretation
- Cpk ≤ Cp always, with equality when the process is centred.
- Cpk < 1: some output is outside specification. Cpk = 1.33: the nearest limit is 4σ away.
- Z_min = 3 × Cpk is the distance to the nearest limit in σ units, so Cpk = 2 corresponds to 6σ short-term.
- Small samples give very uncertain Cpk. With n = 30 and Cpk = 1.33, the 95% CI is roughly 0.97–1.69. Do not over-interpret Cpk computed from 20 parts.

### Worked example (hand)
μ = 25.010, σ_w = 0.012, LSL = 24.95, USL = 25.05.
- Cpu = (25.05 − 25.010) ÷ 0.036 = 1.11 and Cpl = (25.010 − 24.95) ÷ 0.036 = 1.67, so **Cpk = 1.11** (limited by the USL).
- Cp = 0.10 ÷ 0.072 = 1.39. Centring the process would raise Cpk to 1.39.


> [!example] Computed worked example: Full capability study: shaft diameter (Cp, Cpk, Pp, Ppk, Cpm, Z-bench, PPM)

> Shaft diameter, specification **24.950–25.050 mm** (target 25.000). 25 subgroups of 5 consecutive shafts were taken over 5 days (125 values; this is the baseline of [[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]]; simulated, seed 2511).
>
> | Quantity | Formula | Value |
> | :--- | :--- | ---: |
> | Grand mean X̿ | average of all values | 25.0166 |
> | Average range R̄ | mean of subgroup ranges | 0.0290 |
> | σ within | R̄ / d₂ = 0.0290 / 2.326 | 0.01245 |
> | σ overall | sample standard deviation of all 125 values | 0.01510 |
> | **Cp** | (USL − LSL) / 6σ_within | **1.34** |
> | Cpu / Cpl | (USL − X̿)/3σ_w ; (X̿ − LSL)/3σ_w | 0.90 / 1.78 |
> | **Cpk** | min(Cpu, Cpl) | **0.90** |
> | **Pp** | (USL − LSL) / 6σ_overall | **1.10** |
> | **Ppk** | min(Ppu, Ppl) | **0.74** (95% CI ≈ 0.63 to 0.85) |
> | Cpm | (USL − LSL) / 6√(σ_o² + (X̿ − T)²) | 0.74 |
> | Expected PPM (within) | Φ((LSL − X̿)/σ_w) + 1 − Φ((USL − X̿)/σ_w) | 3,616 |
> | Expected PPM (overall) | same with σ_overall | 13,358 |
> | Observed PPM | count outside the specs ÷ 125 | 8,000 |
> | Z.bench within / overall | Φ⁻¹(1 − PPM/10⁶) | 2.69 / 2.22 |
>
> **Interpretation**
>
> 1. **Cp = 1.34** shows that the short-term spread would fit the tolerance if the process were centred.
> 2. **Cpk = 0.90 < Cp**, so the process is **off-centre** (mean 17 µm above target, toward the USL).
> 3. **Ppk = 0.74 < Cpk**, so there is substantial **between-subgroup variation** (drift and shifts over time): σ_overall is 21% larger than σ_within.
> 4. About 1.3% of shafts are expected to be out of specification (almost all oversize), consistent with the scrap complaint.
>
> **Priorities:** (a) re-centre, which is cheap; (b) find and remove the sources of drift (temporal family: thermal growth, tool wear); (c) only then attack within-subgroup variation.
>
> ![[capability_shaft_12.svg]]


## Relationships

- **is part of**: [[Process Capability & Performance]]
- **measures**: [[Process Capability]]
- **uses**: [[Mean (Arithmetic Average)]], [[Specification Limits (USL, LSL, Target)]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]]
- **contrasts with**: [[Cp (Process Capability Ratio)]], [[Ppk (Process Performance Index)]]
- **is related to**: [[Cp (Process Capability Ratio)]], [[Cpm (Taguchi Capability Index)]], [[Occurrence (O)]], [[Sigma Level (Process Sigma)]], [[Statistical Tolerancing]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]], [[Z-Bench (Benchmark Z)]]
- **requires (prerequisite)**: [[Cp (Process Capability Ratio)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Conducting a Capability Study]], [[Process Capability]]
- **is a prerequisite for**: [[Cpm (Taguchi Capability Index)]], [[Ppk (Process Performance Index)]]
- **is illustrated by**: [[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]]
