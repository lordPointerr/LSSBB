---
id: type_ii_error
type: Concept
domain: "Analyze Phase"
aliases: ["Beta error", "false negative", "consumer's risk", "missed detection"]
tags: [lssbb/Concept, domain/analyze]
---
# Type II Error (β, False Negative)

> Failing to reject a false null hypothesis, that is, missing a real effect. Its probability β depends on the true effect size, the variation, the sample size and α. In process terms it is the consumer's risk or a missed signal.

**Examples**
- Concluding that a process change had no effect when it actually reduced defects, so a good improvement is abandoned.
- An SPC chart failing to detect a 1σ shift quickly (Shewhart charts are slow for small shifts; see [[EWMA Chart (Exponentially Weighted Moving Average)|EWMA]] and [[CUSUM Chart (Cumulative Sum)|CUSUM]]).
- Accepting a bad lot ([[Producer's Risk (α) & Consumer's Risk (β)|consumer's risk]]).

**β falls** when the sample size, effect size or α increases, or when the variation (σ) falls, for example by fixing the measurement system or using paired or blocked designs.

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **is related to**: [[Average Run Length (ARL)]], [[Producer's Risk (α) & Consumer's Risk (β)]], [[Sample Size Determination]], [[Statistical Power (1 − β)]]
- **requires (prerequisite)**: [[Null & Alternative Hypotheses]]
- **contrasts with**: [[Type I Error (α, False Positive)]]
- **is a prerequisite for**: [[Statistical Power (1 − β)]]
