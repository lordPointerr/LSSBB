---
id: multiplication_rule
type: Concept
domain: "Statistics & Probability"
aliases: ["AND rule", "independence", "joint probability", "independent events"]
tags: [lssbb/Concept, domain/statistics]
---
# Multiplication Rule & Independence

> The probability that both A and B occur is P(A ∩ B) = P(A) · P(B | A). If A and B are independent, it reduces to P(A) · P(B). This underlies rolled throughput yield, series reliability and redundancy.

```formula
P(A and B) = P(A) × P(B | A)          Independent:  P(A and B) = P(A) × P(B)
```
**Examples**
- **RTY:** three independent steps with yields 0.95, 0.90 and 0.98 give P(a unit passes all three) = 0.95 × 0.90 × 0.98 = **0.838** ([[Rolled Throughput Yield (RTY)]]).
- **Series reliability:** a system works only if both components work. R = 0.99 × 0.98 = 0.970.
- **Redundancy:** two independent pumps, each failing with probability 0.05. P(both fail) = 0.05² = 0.0025.
- **Dependent events:** drawing 2 parts without replacement from 10 that include 2 defectives. P(both defective) = (2/10) × (1/9) = 0.022.

## Relationships

- **is part of**: [[Probability Concepts]]
- **is related to**: [[Addition Rule of Probability]], [[Conditional Probability]], [[Fault Tree Analysis (FTA)]], [[Probability Basics]], [[Reliability Block Diagram (RBD)]], [[Rolled Throughput Yield (RTY)]]
- **is used by**: [[Reliability Block Diagram (RBD)]]
