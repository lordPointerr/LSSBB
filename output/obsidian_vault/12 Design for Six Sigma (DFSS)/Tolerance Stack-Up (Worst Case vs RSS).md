---
id: tolerance_stackup
type: Tool
domain: "Design for Six Sigma (DFSS)"
aliases: ["Tolerance stack", "stack-up analysis", "RSS", "root sum square", "worst case analysis"]
tags: [lssbb/Tool, domain/dfss, phase/improve]
---
# Tolerance Stack-Up (Worst Case vs RSS)

> Analyzing how part tolerances combine in an assembly dimension. Worst-case analysis adds the tolerances linearly (guaranteeing fit but over-conservative); root-sum-square (RSS) and Monte Carlo methods add the variation statistically, which allows looser part tolerances for the same assembly risk.

```formula
Worst case:   T_assy = Σ |aᵢ| Tᵢ
RSS:          T_assy = √( Σ (aᵢ Tᵢ)² )      (aᵢ = sensitivity, usually ±1 for linear stacks)
Based on:     σ²_assy = Σ aᵢ² σᵢ²   (variances of independent parts add)
```
**Example:** 4 parts in a linear stack, each ±0.10 mm.
- Worst case: ±0.40 mm.
- RSS: ±√(4 × 0.01) = **±0.20 mm**.
- If the assembly allows ±0.30 mm, worst case says the design fails, while RSS says it is fine statistically, assuming independent, centred, normally distributed parts whose tolerances represent ±3σ.

**RSS assumptions:** if the parts are not centred (the mean shifts), the real stack is worse. Hence the "inflated" RSS rules (see [[Statistical Tolerancing]]) and Monte Carlo analysis with realistic distributions.


> [!example] Computed worked example: Tolerance stack-up: worst case vs RSS vs Monte Carlo

> Four parts stack linearly into an assembly length of 100 mm. Assembly requirement: **100 ± 0.30 mm**.
>
> | Part | Nominal (mm) | Tolerance (±mm) | Process σ if Cp = 1 (tol/3) |
> | :--- | ---: | ---: | ---: |
> | Housing | 20.0 | 0.10 | 0.0333 |
> | Spacer | 30.0 | 0.15 | 0.0500 |
> | Bearing | 15.0 | 0.08 | 0.0267 |
> | Shaft shoulder | 35.0 | 0.12 | 0.0400 |
>
> | Method | Assembly variation | Meets ±0.30? |
> | :--- | :--- | :--- |
> | Worst case: Σ tolᵢ | ±0.450 mm | No: would need tighter (costlier) part tolerances |
> | RSS: √Σ tolᵢ² | ±0.231 mm | Yes, statistically |
> | Monte Carlo, parts centred, Cp = 1 (200,000 assemblies) | σ = 0.0770; 0.005% outside ±0.30 | Yes |
> | Monte Carlo, every part mean shifted +1σ toward the max | 2.62% outside ±0.30 | **Risky** |
>
> **Lessons:** worst-case analysis is safe but over-conservative. It assumes all parts sit at their limits simultaneously, which almost never happens. RSS and Monte Carlo allow wider, cheaper part tolerances **only if** the part processes are capable *and centred*. A modest systematic shift makes the statistical stack fail, so pair statistical tolerancing with Cpk and centring requirements for suppliers.
>
> ![[tolerance_stack_mc_48.svg]]


## Relationships

- **is part of**: [[Tolerance Design]]
- **uses**: [[Monte Carlo Simulation]], [[Variance]]
- **is related to**: [[Monte Carlo Simulation]], [[Statistical Tolerancing]], [[Tolerance Design (tolerance_design)]], [[Variance]]
- **requires (prerequisite)**: [[Normal Distribution]], [[Variance]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Statistical Tolerancing]], [[Tolerance Design (tolerance_design)]]
