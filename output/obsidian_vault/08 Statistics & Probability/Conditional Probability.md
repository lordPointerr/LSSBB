---
id: conditional_probability
type: Concept
domain: "Statistics & Probability"
aliases: ["Conditional probability", "P(A|B)", "contingency table probability"]
tags: [lssbb/Concept, domain/statistics]
---
# Conditional Probability

> The probability of A given that B has occurred, P(A | B) = P(A ∩ B) ÷ P(B). It is computed from contingency tables and is central to inspection error rates, diagnostic tests and Bayes' theorem.

**Example: defects by shift (1,000 units)**
| | Defective | Good | Total |
|---|---|---|---|
| Day | 12 | 588 | 600 |
| Night | 28 | 372 | 400 |
| Total | 40 | 960 | 1,000 |

- P(defective) = 40/1,000 = 0.040.
- P(defective | night) = 28/400 = **0.070**, and P(defective | day) = 12/600 = 0.020.
- P(night | defective) = 28/40 = **0.70**. Seventy percent of the defectives come from the night shift, which produces only 40% of the volume.

Whether this difference is statistically significant is tested with a [[Chi-Square Test of Independence|χ² test]] or a [[Two-Proportion Test|two-proportion test]].

## Relationships

- **is part of**: [[Probability Concepts]]
- **is related to**: [[Bayes' Theorem]], [[Chi-Square Test of Independence]], [[Contingency Table (Cross-Tabulation)]], [[Kappa Statistic (Cohen's - Fleiss')]], [[Multiplication Rule & Independence]], [[Probability Basics]]
- **requires (prerequisite)**: [[Probability Basics]]
- **is used by**: [[Bayes' Theorem]]
- **is a prerequisite for**: [[Bayes' Theorem]]
