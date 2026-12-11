---
id: within_vs_overall_sigma
type: Concept
domain: "Measure Phase"
aliases: ["Short-term vs long-term variation", "sigma within", "sigma overall", "sigma ST LT"]
tags: [lssbb/Concept, domain/measure]
bok: "ASQ CSSBB V.F.3"
---
# Within vs Overall Standard Deviation (Short- vs Long-Term)

> σ_within (short-term) is estimated from variation inside rational subgroups (R̄/d₂, s̄/c₄, pooled s, or MR̄/1.128) and drives Cp and Cpk. σ_overall (long-term) is the standard deviation of all the data and drives Pp and Ppk. The gap between them measures between-subgroup variation such as shifts and drift.

### Estimators of σ_within
| Data structure | Estimator |
|---|---|
| Subgroups, using ranges | σ̂ = R̄ / d₂ (d₂ depends on subgroup size n; 2.326 for n = 5) |
| Subgroups, using SDs | σ̂ = s̄ / c₄ (c₄ = 0.9400 for n = 5), or the pooled standard deviation |
| Individuals | σ̂ = MR̄ / 1.128 (moving range of 2) |

### Interpreting the ratio
- σ_overall ≈ σ_within: stable; long-term performance matches short-term capability.
- σ_overall ≫ σ_within: between-subgroup variation (shifts in setup, material lots, operators, tool wear). Reducing this gap is often the cheapest improvement, through better setups, controls and standard work.
- The empirical ratio replaces the assumed [[1.5 Sigma Shift|1.5σ shift]].

**Warning:** the within estimate is only meaningful if the subgroups are **rational** (consecutive units made under the same conditions, see [[Rational Subgrouping]]).

## Relationships

- **is part of**: [[Process Capability & Performance]]
- **uses**: [[Control Chart Constants (A₂, D₃, D₄, d₂, c₄, A₃, B₃, B₄)]], [[Rational Subgrouping]]
- **is related to**: [[1.5 Sigma Shift]], [[Control Chart Constants (A₂, D₃, D₄, d₂, c₄, A₃, B₃, B₄)]], [[Cp (Process Capability Ratio)]], [[Cpk (Process Capability Index)]], [[Pp (Process Performance Ratio)]], [[Ppk (Process Performance Index)]], [[Rational Subgrouping]], [[Standard Deviation]], [[X̄-R Chart (Average and Range Chart)]]
- **requires (prerequisite)**: [[Rational Subgrouping]], [[Standard Deviation]]
- **is used by**: [[Cp (Process Capability Ratio)]], [[Cpk (Process Capability Index)]], [[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]]
- **is a prerequisite for**: [[Cp (Process Capability Ratio)]], [[Pp (Process Performance Ratio)]]
