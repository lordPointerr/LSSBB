---
id: hypothesis_testing
type: Methodology
domain: "Analyze Phase"
aliases: ["Significance testing", "statistical test", "hypothesis test"]
tags: [lssbb/Methodology, domain/analyze, phase/analyze, phase/improve, phase/control]
bok: "ASQ CSSBB VI.B · IASSC 3.3"
---
# Hypothesis Testing

> A formal procedure for deciding, from sample data, whether evidence is strong enough to reject a null hypothesis (no effect or no difference) in favour of an alternative, with controlled risks of false positives (α) and false negatives (β).

### The steps
1. **Practical question:** "Does night shift produce more scrap than day shift?"
2. **Hypotheses:** H₀: p_night = p_day; H₁: p_night ≠ p_day ([[Null & Alternative Hypotheses]]).
3. **Risks:** α (usually 0.05), the desired power (0.8–0.9) and the smallest difference that matters, Δ ([[Statistical Power (1 − β)]], [[Effect Size]]).
4. **Choose the test** by data type and design ([[Hypothesis Test Selection Roadmap]]); check the assumptions ([[Assumptions of Statistical Tests]]).
5. **Determine the sample size** ([[Sample Size Determination]]).
6. **Collect data** with a sound plan (random, representative, MSA done).
7. **Compute** the test statistic and the [[p-Value|p-value]], plus a [[Confidence Interval]].
8. **Decide:** p < α → reject H₀; otherwise fail to reject.
9. **Conclude practically:** how big is the effect, and does it matter? ([[Statistical vs Practical Significance]])

### Decision table
| | H₀ true (no real effect) | H₀ false (real effect) |
|---|---|---|
| **Reject H₀** | **Type I error** (α): false alarm | Correct: power (1 − β) |
| **Fail to reject H₀** | Correct (1 − α) | **Type II error** (β): missed effect |

**Courtroom analogy:** H₀ = "innocent". The jury needs evidence beyond reasonable doubt (a small α) to convict. "Not guilty" does not mean "proven innocent", just as "fail to reject" does not prove H₀.

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **uses**: [[Hypothesis Test Selection Roadmap]], [[Null & Alternative Hypotheses]], [[Significance Level (α)]], [[Statistical Power (1 − β)]], [[p-Value]]
- **requires (prerequisite)**: [[Probability Distributions (Overview)]], [[Sampling Distribution]], [[Standard Error (SE)]]
- **is related to**: [[Confidence Interval]], [[Descriptive vs Inferential Statistics]], [[Hypothesis Test Selection Roadmap]], [[Null & Alternative Hypotheses]], [[Root Cause Analysis (RCA)]], [[Root Cause Verification]]
- **is used in**: [[Analyze Phase]], [[Control Phase]], [[Improve Phase]]
- **is used by**: [[Pilot Study]], [[Root Cause Verification]]
- **is a prerequisite for**: [[Chi-Square Goodness-of-Fit Test]], [[Chi-Square Test of Independence]], [[F-Test for Two Variances]], [[Nonparametric Tests (Overview)]], [[One-Proportion Test]], [[One-Sample t-Test]], [[Two-Proportion Test]]
