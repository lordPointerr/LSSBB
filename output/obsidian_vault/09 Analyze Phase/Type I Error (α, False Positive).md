---
id: type_i_error
type: Concept
domain: "Analyze Phase"
aliases: ["Alpha error", "false positive", "false alarm", "producer's risk"]
tags: [lssbb/Concept, domain/analyze]
---
# Type I Error (α, False Positive)

> Rejecting a true null hypothesis, that is, concluding there is an effect or difference when there is none. Its probability, α (the significance level), is chosen by the analyst, typically 0.05. In process terms it is the producer's risk or a false alarm.

**Examples**
- Concluding a new supplier is worse when it is not, so a good supplier is rejected.
- In SPC: a point beyond 3σ limits on a stable process, which happens with probability 0.0027 per point ([[Average Run Length (ARL)]]).
- In acceptance sampling: rejecting a good lot ([[Producer's Risk (α) & Consumer's Risk (β)|producer's risk]]).

**Controlling it:** choose α before testing. Running many tests inflates the overall false-alarm rate ([[Multiple Comparisons Problem]]).

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **contrasts with**: [[Type II Error (β, False Negative)]]
- **is related to**: [[Average Run Length (ARL)]], [[Multiple Comparisons Problem]], [[Producer's Risk (α) & Consumer's Risk (β)]], [[Significance Level (α)]]
- **requires (prerequisite)**: [[Null & Alternative Hypotheses]]
