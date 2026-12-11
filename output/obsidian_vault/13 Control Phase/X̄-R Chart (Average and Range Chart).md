---
id: xbar_r_chart
type: Chart
domain: "Control Phase"
aliases: ["Xbar-R", "X-bar R chart", "average and range chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
bok: "ASQ CSSBB VIII.A.3 · IASSC 5.2"
---
# X̄-R Chart (Average and Range Chart)

> A control-chart pair for continuous data in small rational subgroups (typically n = 2–9, most often 4–5). The X̄ chart monitors the process centre (X̿ ± A₂R̄); the R chart monitors the within-subgroup spread (D₃R̄ to D₄R̄).

```formula
X̄ chart:  CL = X̿,   UCL/LCL = X̿ ± A₂ R̄
R chart:  CL = R̄,   UCL = D₄ R̄,   LCL = D₃ R̄       (n = 5: A₂ = 0.577, D₃ = 0, D₄ = 2.114)
```
### Reading the pair
- **Read the R chart first.** If the spread is unstable, the X̄ limits (based on R̄) are not meaningful.
- **X̄ chart signals** mean the process centre moved (setup, material, temperature).
- **R chart signals** mean the consistency changed (wear, loose fixture, a new operator, a mixed stream).

**Why averages?** By the [[Central Limit Theorem (CLT)|CLT]], X̄ is close to normal even if the individuals are not, and subgroup averages are more sensitive to shifts than individual values.


> [!example] Computed worked example: X̄-R chart: detecting a shift in the process mean

> Bore diameter (mm): 25 subgroups of 5 consecutive parts, one subgroup per hour. Control limits come from the first 17 subgroups (Phase I, stable); later subgroups are monitored (Phase II). Illustrative data, seed 1956.
>
> | Quantity | Formula | Value |
> | :--- | :--- | ---: |
> | X̿ | mean of subgroup means (Phase I) | 9.9971 |
> | R̄ | mean range (Phase I) | 0.0516 |
> | A₂, D₃, D₄ (n = 5) | table | 0.577, 0, 2.114 |
> | X̄ chart limits | X̿ ± A₂R̄ | 9.9673 to 10.0268 |
> | R chart limits | D₃R̄ to D₄R̄ | 0 to 0.1092 |
> | σ_within | R̄/d₂ | 0.0222 |
>
> **X̄ chart:** Out-of-control signals found:
> - **1 point beyond 3σ** at point(s) 18, 19, 20, 21, 22
> - **9 in a row on one side** at point(s) 23, 24, 25
> - **2 of 3 beyond 2σ** at point(s) 19, 20, 21, 22, 23, 24, 25
> - **4 of 5 beyond 1σ** at point(s) 20, 21, 22, 23, 24, 25
>
> **R chart:** No out-of-control signals: the process appears **stable** (common-cause variation only).
>
> **Interpretation:** the spread (R chart) stayed stable, but the centre moved up by about 32 µm from subgroup 18. That is ≈ 1.4σ of individual parts, or ≈ 3.2σ of subgroup means, which is why the X̄ chart catches it at once. That pattern points to a setup-type cause (new tool insert, offset change, new material lot) rather than a loss of precision. Following the OCAP: check the tool change log at hour 18, re-centre, and record the cause.
>
> ![[xbar_r_example_52.svg]]
> *Vertical line: end of Phase I (limits computed) and start of monitoring.*


## Relationships

- **is part of**: [[Control Charts for Variables Data]]
- **is a type of**: [[Control Chart]]
- **uses**: [[Central Limit Theorem (CLT)]], [[Control Chart Constants (A₂, D₃, D₄, d₂, c₄, A₃, B₃, B₄)]], [[Rational Subgrouping]]
- **is related to**: [[Central Limit Theorem (CLT)]], [[Continuous (Variables) Data]], [[Control Chart Constants (A₂, D₃, D₄, d₂, c₄, A₃, B₃, B₄)]], [[Range]], [[Rational Subgrouping]], [[Short-Run SPC (DNOM, Z-MR Charts)]], [[Three-Way Chart (I-MR-R-S)]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]], [[X̄-S Chart (Average and Standard Deviation Chart)]]
- **requires (prerequisite)**: [[Central Limit Theorem (CLT)]], [[Control Chart Constants (A₂, D₃, D₄, d₂, c₄, A₃, B₃, B₄)]], [[Control Chart]], [[Rational Subgrouping]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Measurement Stability (Drift)]]
- **is an alternative to**: [[Median Chart]], [[Pre-Control]], [[X̄-S Chart (Average and Standard Deviation Chart)]]
- **is illustrated by**: [[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]]
