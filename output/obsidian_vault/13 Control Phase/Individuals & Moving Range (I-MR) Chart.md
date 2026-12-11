---
id: imr_chart
type: Chart
domain: "Control Phase"
aliases: ["I-MR", "XmR", "individuals chart", "X-MR chart", "process behaviour chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
bok: "ASQ CSSBB VIII.A.3 · IASSC 5.2"
---
# Individuals & Moving Range (I-MR) Chart

> A control-chart pair for individual measurements (subgroup size 1). The I chart plots each value with limits X̄ ± 2.66·MR̄; the MR chart plots the absolute differences between consecutive values with UCL = 3.267·MR̄. It is used for slow, batch or transactional processes.

```formula
MRᵢ = |xᵢ − xᵢ₋₁|      σ̂ = MR̄ / 1.128
I chart:  CL = x̄,  UCL/LCL = x̄ ± 2.66 MR̄
MR chart: CL = MR̄,  UCL = 3.267 MR̄,  LCL = 0
```
**Use it when:** one measurement per period (daily cost, weekly complaints, each batch's assay), destructive or expensive tests, transactional cycle times, low-volume processes.

**Cautions:** individuals charts are sensitive to strong non-normality (for example very skewed times), so consider a transformation or a more robust approach. They are slow for small shifts ([[Average Run Length (ARL)]]). Do not use the overall standard deviation for the limits.


> [!example] Computed worked example: I-MR chart: daily invoice processing time

> Average processing time per invoice (hours), one value per working day for 30 days (illustrative data, seed 1924):
>
> ```text
> 4.76  5.93  4.82  6.49  6.86  6.20  5.94  6.38  5.35  6.32
> 6.06  5.45  6.04  6.46  5.88  5.87  5.79  6.25  5.69  5.38
> 5.72  9.27  5.65  5.59  5.61  5.82  5.83  5.79  5.68  6.26
> ```
>
> | Quantity | Formula | Value |
> | :--- | :--- | ---: |
> | x̄ (centre line) | mean of 30 values | 5.971 |
> | MR̄ | mean of 29 moving ranges | 0.693 |
> | σ_within | MR̄/1.128 | 0.614 |
> | I chart UCL / LCL | x̄ ± 2.66·MR̄ | 7.815 / 4.128 |
> | MR chart UCL | 3.267·MR̄ | 2.264 |
>
> Out-of-control signals found:
> - **1 point beyond 3σ** at point(s) 22
>
> **Investigation (OCAP):** day 22 coincided with an ERP outage (an assignable cause). It was excluded with a documented reason, and the limits were recomputed: centre line 5.858, limits 4.623 to 7.093. The remaining data are stable: this is the baseline for improvement. **Note:** the MR chart shows two high moving ranges, around day 22 (into and out of the spike). That is expected, so don't double-count it as a separate signal.
>
> ![[imr_chart_example_51.svg]]


## Relationships

- **is part of**: [[Control Charts for Variables Data]]
- **is a type of**: [[Control Chart]]
- **uses**: [[Control Chart Constants (A₂, D₃, D₄, d₂, c₄, A₃, B₃, B₄)]]
- **is related to**: [[Continuous (Variables) Data]], [[Control Chart Constants (A₂, D₃, D₄, d₂, c₄, A₃, B₃, B₄)]], [[EWMA Chart (Exponentially Weighted Moving Average)]], [[Run Chart]], [[Short-Run SPC (DNOM, Z-MR Charts)]]
- **requires (prerequisite)**: [[Control Chart]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is an alternative to**: [[EWMA Chart (Exponentially Weighted Moving Average)]]
- **is used by**: [[Example Project 3- Reducing Emergency Department Waiting (Healthcare Lean Six Sigma)]]
