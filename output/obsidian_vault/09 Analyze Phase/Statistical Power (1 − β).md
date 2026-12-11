---
id: power
type: Metric
domain: "Analyze Phase"
aliases: ["Power", "1 - beta", "power analysis"]
tags: [lssbb/Metric, domain/analyze, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.B.2"
---
# Statistical Power (1 − β)

> The probability that a test correctly rejects a false null hypothesis, that is, detects an effect of a specified size. Power increases with sample size, effect size and α, and decreases with variation. 0.80–0.90 is a common target.

### What raises power
| Lever | Effect |
|---|---|
| Larger sample size n | ↑ power (the SE shrinks with √n) |
| Larger true effect Δ | ↑ power |
| Smaller σ (better MSA, blocking, pairing) | ↑ power, often the cheapest lever |
| Larger α | ↑ power (but more false alarms) |
| One-tailed test (if justified) | ↑ power in the hypothesized direction |

**Use power analysis before collecting data.** A study with 20% power is likely to "find nothing" even if the improvement is real, and that is a costly way to kill good ideas. After a non-significant result, ask "what effect size could this test have detected?"

See the power curves in [[Sample Size Determination]].

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **is related to**: [[Effect Size]], [[One-Tailed vs Two-Tailed Tests]], [[Replication]], [[Sample Size Determination]], [[Type II Error (β, False Negative)]]
- **requires (prerequisite)**: [[Effect Size]], [[Type II Error (β, False Negative)]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is used by**: [[Hypothesis Testing]], [[Sample Size Determination]]
- **is a prerequisite for**: [[Sample Size Determination]]
