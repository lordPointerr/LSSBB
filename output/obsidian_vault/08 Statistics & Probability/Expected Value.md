---
id: expected_value
type: Concept
domain: "Statistics & Probability"
aliases: ["Expectation", "mean of a random variable", "E[X]"]
tags: [lssbb/Concept, domain/statistics]
---
# Expected Value

> The long-run average outcome of a random variable, E[X] = Σ x·p(x) (or ∫ x f(x) dx). It is used for expected costs, decision analysis and risk, along with the rules E[aX + b] = aE[X] + b and Var(aX + b) = a²Var(X).

**Example: expected warranty cost per unit**
| Outcome | Cost | Probability |
|---|---|---|
| No failure | $0 | 0.95 |
| Minor repair | $40 | 0.04 |
| Replacement | $300 | 0.01 |

E[cost] = 0 × 0.95 + 40 × 0.04 + 300 × 0.01 = **$4.60 per unit**. On 200,000 units that is $920,000 a year, a quantified [[Cost of Poor Quality (COPQ)|COPQ]] figure to compare against the cost of a design fix.

<!-- ===================================================== DISTRIBUTIONS -->

## Relationships

- **is part of**: [[Probability Concepts]]
- **is related to**: [[Cost-Benefit Analysis]], [[Risk Analysis & Mitigation (Solutions)]], [[Variance]]
