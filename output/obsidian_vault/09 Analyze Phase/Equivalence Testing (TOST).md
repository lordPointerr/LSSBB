---
id: equivalence_testing
type: Statistical Test
domain: "Analyze Phase"
aliases: ["TOST", "two one-sided tests", "equivalence test", "non-inferiority test"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/improve, phase/control]
---
# Equivalence Testing (TOST)

> A test that demonstrates two treatments are practically equivalent (their difference lies within ±δ) using two one-sided tests. Equivalence is shown when the 90% confidence interval of the difference lies entirely within (−δ, +δ). It is used to prove "no meaningful change".

### Why it is needed
A non-significant ordinary t-test does **not** prove two things are the same, because it might just have low power. When you must *prove* sameness (a new supplier, a gage, a site transfer, a cheaper material), flip the hypotheses:

```formula
H₀: |μ₁ − μ₂| ≥ δ  (not equivalent)        H₁: |μ₁ − μ₂| < δ  (equivalent)
Test 1: t₁ = (d̄ + δ)/SE > t_{α, df}    Test 2: t₂ = (d̄ − δ)/SE < −t_{α, df}
```
### Example: new vs old gage, δ = 0.02 mm
The mean difference is 0.004 mm with SE = 0.006 and df = 58.
- t₁ = (0.004 + 0.02)/0.006 = 4.00 (p = 0.0001).
- t₂ = (0.004 − 0.02)/0.006 = −2.67 (p = 0.005).
- Both are < 0.05, so the gages are **equivalent**. Equivalently, the 90% CI (−0.006, 0.014) lies inside ±0.02.

**Non-inferiority** is the one-sided version: show the new process is not worse than the old by more than δ.

<!-- ================================================================ MEANS -->

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **is related to**: [[Confidence Interval]], [[Statistical vs Practical Significance]], [[Two-Sample t-Test]]
- **is used in**: [[Control Phase]], [[Improve Phase]]
