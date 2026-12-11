---
id: p_chart
type: Chart
domain: "Control Phase"
aliases: ["p chart", "fraction defective chart", "proportion chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
bok: "ASQ CSSBB VIII.A.3 · IASSC 5.2"
---
# p Chart (Proportion Defective)

> An attribute control chart for the proportion of defective (nonconforming) units per subgroup, based on the binomial distribution. Limits p̄ ± 3√(p̄(1 − p̄)/nᵢ) vary with subgroup size, so it handles variable sample sizes.

```formula
p̄ = Σ defectives / Σ inspected        UCLᵢ, LCLᵢ = p̄ ± 3 √( p̄(1 − p̄) / nᵢ )   (LCL ≥ 0)
```
**Use it for:** % late deliveries per day (different daily volumes), % defective invoices per week, % first-pass failures per lot.

**Tips:** subgroup sizes should be large enough that n·p̄ ≥ about 5 (otherwise most points are 0). If many points fall outside the limits with very large n, suspect **overdispersion**, and use the [[Laney p′ - u′ Charts (Overdispersion)|Laney p′ chart]].


> [!example] Computed worked example: p chart with varying subgroup sizes: late deliveries per day

> Daily shipments (n varies) and late deliveries (illustrative data, seed 1931):
>
> | Day | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
> | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
> | Shipped | 320 | 273 | 307 | 214 | 261 | 312 | 159 | 174 | 209 | 318 | 240 | 277 | 243 |
> | Late | 23 | 19 | 15 | 9 | 15 | 25 | 2 | 13 | 11 | 28 | 16 | 17 | 19 |
>
> | Day | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
> | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
> | Shipped | 152 | 162 | 294 | 319 | 311 | 293 | 273 | 274 | 217 | 312 | 169 | 300 |
> | Late | 7 | 13 | 16 | 49 | 18 | 13 | 10 | 15 | 7 | 20 | 16 | 20 |
>
> p̄ = Σ late / Σ shipped = 416 / 6,383 = **0.0652**. The limits vary with each day's n: UCLᵢ = p̄ + 3√(p̄(1 − p̄)/nᵢ), for example 0.1066 for the largest day and 0.1252 for the smallest.
>
> Out-of-control signals found:
> - **1 point beyond 3σ** at point(s) 17
>
> **Next step:** investigate day 17 (a carrier no-show?). If its cause is found and removed, the process is stable at about 6% late. Reducing that common-cause level needs a DMAIC project, not daily firefighting.
>
> ![[p_chart_example_53.svg]]


## Relationships

- **is part of**: [[Control Charts for Attribute Data]]
- **is a type of**: [[Control Chart]]
- **uses**: [[Binomial Distribution]]
- **is related to**: [[Analysis of Means (ANOM)]], [[Binomial Distribution]], [[Capability for Attribute Data]], [[Defective]], [[Discrete (Attribute) Data]], [[Laney p′ - u′ Charts (Overdispersion)]], [[np Chart (Number Defective)]]
- **requires (prerequisite)**: [[Binomial Distribution]], [[Control Chart]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Capability for Attribute Data]]
- **is an alternative to**: [[np Chart (Number Defective)]]
- **is extended by**: [[Laney p′ - u′ Charts (Overdispersion)]]
- **is illustrated by**: [[Example Project 2- Reducing Invoice Errors (Transactional DMAIC)]]
