---
id: c_chart
type: Chart
domain: "Control Phase"
aliases: ["c chart", "count chart", "defects chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
---
# c Chart (Count of Defects)

> An attribute control chart for the number of defects (nonconformities) per inspection unit when the area of opportunity is constant, based on the Poisson distribution, with limits c̄ ± 3√c̄.

```formula
CL = c̄        UCL/LCL = c̄ ± 3 √c̄      (LCL ≥ 0)
```
**Example:** paint defects per car body (same body size), with c̄ = 4.2. UCL = 4.2 + 3 × 2.05 = **10.35**; LCL = 0. A body with 12 defects signals.

The inspection unit (one body, 100 m of cable, one invoice) must stay the same. Otherwise, use a [[u Chart (Defects per Unit)]].

## Relationships

- **is part of**: [[Control Charts for Attribute Data]]
- **is a type of**: [[Control Chart]]
- **uses**: [[Poisson Distribution]]
- **is an alternative to**: [[u Chart (Defects per Unit)]]
- **requires (prerequisite)**: [[Control Chart]], [[Poisson Distribution]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is related to**: [[Defect]], [[Discrete (Attribute) Data]], [[Poisson Distribution]], [[Poisson Rate Test (1- and 2-Sample)]], [[g Chart & t Chart (Rare Events)]]
- **is a prerequisite for**: [[u Chart (Defects per Unit)]]
