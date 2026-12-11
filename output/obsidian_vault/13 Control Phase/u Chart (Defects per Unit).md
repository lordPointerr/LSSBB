---
id: u_chart
type: Chart
domain: "Control Phase"
aliases: ["u chart", "defects per unit chart", "DPU chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
---
# u Chart (Defects per Unit)

> An attribute control chart for the average number of defects per unit when the area of opportunity varies between subgroups, based on the Poisson distribution. Limits ū ± 3√(ū/nᵢ) vary with subgroup size.

```formula
uᵢ = cᵢ / nᵢ        ū = Σcᵢ / Σnᵢ        UCLᵢ, LCLᵢ = ū ± 3 √( ū / nᵢ )
```
**Use it for:** errors per 100 lines of code (varying module sizes), defects per m² (different roll lengths), medication errors per 1,000 doses (varying volume).


> [!example] Computed worked example: c chart and u chart: counting defects

> **c chart (constant area of opportunity):** paint defects counted on 25 car bodies of the same model. c̄ = 4.04; UCL = c̄ + 3√c̄ = **10.07**; LCL = 0.00.
>
> Out-of-control signals found:
> - **1 point beyond 3σ** at point(s) 20
>
> **u chart (varying area of opportunity):** medication administration errors per 1,000 doses, weekly, with weekly volumes between 3,000 and 6,500 doses. ū = Σ errors / Σ thousands of doses = 84 / 100.38 = **0.837**; UCLᵢ = ū + 3√(ū/nᵢ).
>
> Out-of-control signals found:
> - **1 point beyond 3σ** at point(s) 13
>
> **Why u and not c for the hospital?** The number of doses changes every week, so raw counts would rise and fall with volume. Normalizing by exposure (per 1,000 doses) makes the weeks comparable.
>
> ![[c_u_chart_example_54.svg]]


## Relationships

- **is part of**: [[Control Charts for Attribute Data]]
- **is a type of**: [[Control Chart]]
- **uses**: [[Defects per Unit (DPU)]], [[Poisson Distribution]]
- **is related to**: [[Defect]], [[Defects per Unit (DPU)]], [[Laney p′ - u′ Charts (Overdispersion)]], [[Poisson Distribution]], [[Poisson Rate Test (1- and 2-Sample)]]
- **requires (prerequisite)**: [[c Chart (Count of Defects)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Capability for Attribute Data]]
- **is an alternative to**: [[c Chart (Count of Defects)]]
- **is extended by**: [[Laney p′ - u′ Charts (Overdispersion)]]
- **is illustrated by**: [[Michigan Keystone ICU Project- Central-Line Infections (2003–2005)]]
