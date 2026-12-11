---
id: interaction_effect
type: Concept
domain: "Improve Phase"
aliases: ["Interaction", "two-factor interaction", "2FI", "synergy", "antagonism"]
tags: [lssbb/Concept, domain/improve]
bok: "ASQ CSSBB VII.A · IASSC 4.4"
---
# Interaction Effect

> An interaction exists when the effect of one factor on the response depends on the level of another factor. It appears as non-parallel lines on an interaction plot, and OFAT experimentation cannot detect it.

```formula
Effect(AB) = ½ [ (effect of A at B+) − (effect of A at B−) ] = ȳ(AB = +) − ȳ(AB = −)
```
**Same 2² example as [[Main Effect]]:** the effect of A at B− is 72 − 60 = 12, and at B+ it is 68 − 54 = 14. So AB = ½(14 − 12) = **+1**, a negligible interaction.

**Real-world interactions:** the best baking time depends on oven temperature; a drug dose's effect depends on body weight; in welding, current and travel speed interact on penetration; in a call centre, the effect of a script depends on agent tenure.

**Why it matters:** with a strong interaction, the best setting of A depends on B, so optimizing one factor at a time gives the wrong answer.

## Relationships

- **is part of**: [[DOE Fundamentals & Planning]]
- **is related to**: [[Effect Estimation (Contrasts & Yates)]], [[Full Factorial Design (2ᵏ)]], [[Interaction Plot]], [[Main Effect]], [[One-Factor-at-a-Time (OFAT)]], [[Two-Way ANOVA]]
- **is a prerequisite for**: [[Full Factorial Design (2ᵏ)]], [[Two-Way ANOVA]]
