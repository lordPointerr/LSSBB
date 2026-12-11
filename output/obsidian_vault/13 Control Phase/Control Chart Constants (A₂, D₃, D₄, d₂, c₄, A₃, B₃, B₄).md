---
id: control_chart_constants
type: Concept
domain: "Control Phase"
aliases: ["Control chart factors", "d2", "c4", "A2", "D3", "D4", "A3", "B3", "B4", "E2"]
tags: [lssbb/Concept, domain/control]
---
# Control Chart Constants (A₂, D₃, D₄, d₂, c₄, A₃, B₃, B₄)

> Tabulated factors, depending on subgroup size n, that convert average ranges or standard deviations into control limits and estimates of σ: d₂ and c₄ (unbiasing constants), A₂, D₃, D₄ (X̄-R charts), A₃, B₃, B₄ (X̄-S charts) and E₂ = 3/d₂ for individuals.

```formula
σ̂ = R̄/d₂ = s̄/c₄      A₂ = 3/(d₂√n)      A₃ = 3/(c₄√n)      E₂ = 3/d₂ (= 2.66 for n = 2)
D₃, D₄ = 1 ∓ 3·d₃/d₂ (truncated at 0)      B₃, B₄ = 1 ∓ 3·√(1 − c₄²)/c₄
```

> [!example] Computed worked example: Control chart constants derived from first principles

> **d₂** = E[R]/σ, computed by numerical integration of ∫[1 − Φ(x)ⁿ − (1 − Φ(x))ⁿ]dx. **d₃** = SD(R)/σ, estimated by simulating 400,000 subgroups (published value in brackets). **c₄** = E[s]/σ = √(2/(n − 1))·Γ(n/2)/Γ((n − 1)/2). The chart factors follow from these:
>
> | n | d₂ | d₃ sim. (table) | c₄ | A₂ | D₃ | D₄ | A₃ | B₃ | B₄ | E₂ = 3/d₂ |
> | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
> | 2 | 1.128 | 0.852 (0.853) | 0.7979 | 1.880 | 0.000 | 3.268 | 2.659 | 0.000 | 3.267 | 2.659 |
> | 3 | 1.693 | 0.889 (0.888) | 0.8862 | 1.023 | 0.000 | 2.574 | 1.954 | 0.000 | 2.568 | 1.772 |
> | 4 | 2.059 | 0.880 (0.880) | 0.9213 | 0.729 | 0.000 | 2.282 | 1.628 | 0.000 | 2.266 | 1.457 |
> | 5 | 2.326 | 0.866 (0.864) | 0.9400 | 0.577 | 0.000 | 2.114 | 1.427 | 0.000 | 2.089 | 1.290 |
> | 6 | 2.534 | 0.848 (0.848) | 0.9515 | 0.483 | 0.000 | 2.004 | 1.287 | 0.030 | 1.970 | 1.184 |
> | 7 | 2.704 | 0.833 (0.833) | 0.9594 | 0.419 | 0.076 | 1.924 | 1.182 | 0.118 | 1.882 | 1.109 |
> | 8 | 2.847 | 0.821 (0.820) | 0.9650 | 0.373 | 0.136 | 1.864 | 1.099 | 0.185 | 1.815 | 1.054 |
> | 9 | 2.970 | 0.807 (0.808) | 0.9693 | 0.337 | 0.184 | 1.816 | 1.032 | 0.239 | 1.761 | 1.010 |
> | 10 | 3.078 | 0.797 (0.797) | 0.9727 | 0.308 | 0.223 | 1.777 | 0.975 | 0.284 | 1.716 | 0.975 |
>
> **Use:** X̄-R: X̿ ± A₂R̄; R chart: D₃R̄, D₄R̄. X̄-S: X̿ ± A₃s̄; S chart: B₃s̄, B₄s̄. Individuals (moving range of 2): x̄ ± E₂·MR̄ = x̄ ± 2.66·MR̄, with MR UCL = D₄·MR̄ = 3.267·MR̄. Estimate σ_within = R̄/d₂ = s̄/c₄ = MR̄/1.128.


<!-- ======================================================= VARIABLES CHARTS -->

## Relationships

- **is part of**: [[SPC Fundamentals]]
- **is related to**: [[Individuals & Moving Range (I-MR) Chart]], [[Range]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]], [[X̄-R Chart (Average and Range Chart)]], [[X̄-S Chart (Average and Standard Deviation Chart)]]
- **is used by**: [[Control Limits]], [[Individuals & Moving Range (I-MR) Chart]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]], [[X̄-R Chart (Average and Range Chart)]], [[X̄-S Chart (Average and Standard Deviation Chart)]]
- **is a prerequisite for**: [[X̄-R Chart (Average and Range Chart)]]
