---
id: normal_distribution
type: Distribution
domain: "Statistics & Probability"
aliases: ["Gaussian distribution", "bell curve", "normal curve"]
tags: [lssbb/Distribution, domain/statistics]
bok: "ASQ CSSBB V.E.2 · IASSC 2.2"
---
# Normal Distribution

> The symmetric, bell-shaped continuous distribution defined by its mean μ and standard deviation σ. It arises when many small independent effects add up (central limit theorem) and is the basis of most capability indices, control limits and parametric tests.

```formula
f(x) = 1/(σ√(2π)) · exp( −(x − μ)² / (2σ²) )        mean = median = mode = μ
```
**Properties:** symmetric; defined completely by μ and σ; the tails extend infinitely but thin out fast; a linear function of a normal is normal; sums of independent normals are normal.

**Where it fits (and where not):** dimensions, fill weights and averages of subgroups often fit well. Cycle times, counts, bounded characteristics and failure times often do **not**. Check with a [[Normal Probability Plot]] or [[Normality Tests]].


> [!example] Computed worked example: Normal probabilities: how many bottles are under- or over-filled?

> A filler runs at μ = 502.0 g with σ = 1.5 g (normal). Specification: 500–506 g.
>
> | Question | Calculation | Answer |
> | :--- | :--- | :--- |
> | P(underfill) | Z = (500 − 502)/1.5 = −1.333 → Φ(−1.333) | **9.12%** |
> | P(overfill) | Z = (506 − 502)/1.5 = 2.667 → 1 − Φ(2.667) | **0.38%** |
> | Total out of spec | sum | **9.50%** (95,042 PPM) |
> | Re-centre to μ = 503 | each tail Φ(−2.000) | 4.55% total |
> | Re-centre and cut σ to 1.0 | 2 × Φ(−3) | 0.27% total |
> | σ needed for ≤ 0.1% underfill at μ = 503 | σ ≤ 3 / Φ⁻¹(0.999) = 3 / 3.090 | σ ≤ **0.971 g** |
> | 1st percentile of fills (current) | μ + Φ⁻¹(0.01)·σ = 502.0 − 2.326 × 1.5 | 498.51 g |
>
> **Lesson:** centring the process halves the defects at almost no cost. Reducing σ (a DMAIC project) is what makes it capable.
>
> ![[normal_probabilities_19.svg]]


## Relationships

- **is part of**: [[Probability Distributions]]
- **is related to**: [[Central Limit Theorem (CLT)]], [[Continuous (Variables) Data]], [[Empirical Rule (68-95-99.7)]], [[Normal Probability Plot]], [[Normality Tests]], [[Probability Distributions (Overview)]], [[Standard Normal Distribution & Z-Scores]]
- **requires (prerequisite)**: [[Probability Distributions (Overview)]], [[Standard Deviation]]
- **is a prerequisite for**: [[Central Limit Theorem (CLT)]], [[Chi-Square (χ²) Distribution]], [[Empirical Rule (68-95-99.7)]], [[Process Capability]], [[Standard Normal Distribution & Z-Scores]], [[Student's t Distribution]], [[Tolerance Stack-Up (Worst Case vs RSS)]]
- **has subtype**: [[Standard Normal Distribution & Z-Scores]]
- **is used by**: [[Empirical Rule (68-95-99.7)]]
- **is illustrated by**: [[Sony Television Colour Density (Taguchi's Example)]]
