---
id: probability_basics
type: Concept
domain: "Statistics & Probability"
aliases: ["Probability", "sample space", "event", "complement rule"]
tags: [lssbb/Concept, domain/statistics]
bok: "ASQ CSSBB V.E.1"
---
# Probability Basics

> Probability measures the likelihood of an event on a scale from 0 (impossible) to 1 (certain). Key ideas are the sample space, events, complements, and classical, empirical and subjective probabilities.

- **Sample space (S):** all possible outcomes. For example {0, 1, 2, … defects}.
- **Event:** a subset of outcomes. For example "at least one defect".
- **Complement:** P(not A) = 1 − P(A). Example: P(at least one defect) = 1 − P(zero defects).
- **Classical probability:** equally likely outcomes, so P = favourable ÷ total (dice, cards).
- **Empirical (relative frequency):** P ≈ count ÷ trials. For example 37 late deliveries in 1,000 gives 0.037.
- **Subjective:** expert judgment, as in FMEA occurrence estimates or Delphi.

**Example:** a process makes 2% defective units. P(a unit is good) = 0.98. P(all 10 units in a box are good) = 0.98¹⁰ = 0.817 (by the [[Multiplication Rule & Independence]], assuming independence). P(at least one defective in the box) = 1 − 0.817 = **0.183**.

## Relationships

- **is part of**: [[Probability Concepts]]
- **is related to**: [[Addition Rule of Probability]], [[Conditional Probability]], [[Multiplication Rule & Independence]]
- **is a prerequisite for**: [[Binomial Distribution]], [[Conditional Probability]], [[Poisson Distribution]], [[Probability Distributions (Overview)]]
