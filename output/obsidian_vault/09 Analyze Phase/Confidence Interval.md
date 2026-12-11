---
id: confidence_interval
type: Concept
domain: "Analyze Phase"
aliases: ["CI", "confidence limits", "interval estimate", "margin of error"]
tags: [lssbb/Concept, domain/analyze]
bok: "ASQ CSSBB VI.B.3 · IASSC 3.2"
---
# Confidence Interval

> A range computed from sample data that, with a stated confidence level (for example 95%), is expected to contain the true population parameter: point estimate ± critical value × standard error. It conveys both the estimate and its uncertainty.

```formula
Mean (σ unknown):   x̄ ± t_{α/2, n−1} · s/√n
Proportion (Wald):  p̂ ± z_{α/2} · √(p̂(1 − p̂)/n)      (Wilson interval better for small n or extreme p)
Difference of means: (x̄₁ − x̄₂) ± t · √(s₁²/n₁ + s₂²/n₂)
Variance:  [ (n−1)s²/χ²_upper ,  (n−1)s²/χ²_lower ]
```
**Correct interpretation:** if we repeated the sampling many times, about 95% of the intervals constructed this way would contain the true parameter. A computed interval either contains it or not; "95%" describes the method.

**Link to tests:** a 95% CI that excludes the hypothesized value ⇔ a two-sided test rejects H₀ at α = 0.05.

**Example (proportion):** 14 defectives in 400 gives p̂ = 3.5%, with a Wilson 95% CI of **2.1% to 5.8%**.


> [!example] Computed worked example: What '95% confidence' means: 50 simulated confidence intervals

> Fifty samples of n = 10 are drawn from a process with true mean μ = 100 and σ = 15. For each, the 95% t-interval x̄ ± t(0.975, 9)·s/√n is computed. **47 of 50** intervals contain μ (about 95% is expected in the long run).
>
> ![[ci_coverage_23.svg]]
>
> The confidence is in the **procedure**. Any single interval either contains μ or not. Narrower intervals need larger n (width ∝ 1/√n).


## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **uses**: [[Point Estimate & Estimator Properties]], [[Standard Error (SE)]], [[Student's t Distribution]]
- **is related to**: [[Central Limit Theorem (CLT)]], [[Confidence vs Prediction Intervals (Regression)]], [[Descriptive vs Inferential Statistics]], [[Equivalence Testing (TOST)]], [[Hypothesis Testing]], [[Point Estimate & Estimator Properties]], [[Sample Size Determination]], [[Significance Level (α)]], [[Standard Error (SE)]], [[Statistical vs Practical Significance]], [[Student's t Distribution]]
- **requires (prerequisite)**: [[Point Estimate & Estimator Properties]], [[Standard Error (SE)]], [[Student's t Distribution]]
- **is a prerequisite for**: [[One-Sample t-Test]]
