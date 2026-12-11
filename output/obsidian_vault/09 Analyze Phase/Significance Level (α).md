---
id: significance_level
type: Concept
domain: "Analyze Phase"
aliases: ["Alpha", "α level", "level of significance"]
tags: [lssbb/Concept, domain/analyze]
---
# Significance Level (α)

> The maximum Type I error probability the analyst is willing to accept, chosen before the test (commonly 0.05; 0.01 for high-stakes conclusions; 0.10 for screening). It defines the rejection region, and 1 − α is the confidence level of the matching confidence interval.

**Choosing α:**
- **0.10:** screening experiments, where missing a factor is worse than a false alarm.
- **0.05:** the default convention (going back to Fisher).
- **0.01** or lower: decisions that are costly or safety-related, or many simultaneous tests.

Weigh the consequences of each error type. If missing a real safety problem is catastrophic, accept a higher α to gain power.

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **is related to**: [[Confidence Interval]], [[Type I Error (α, False Positive)]], [[p-Value]]
- **is used by**: [[Hypothesis Testing]]
