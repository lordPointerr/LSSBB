---
id: main_effect
type: Concept
domain: "Improve Phase"
aliases: ["Main effects", "factor effect"]
tags: [lssbb/Concept, domain/improve]
---
# Main Effect

> The average change in the response when a factor moves from its low to its high level, averaged over the levels of all other factors: effect = ȳ(+) − ȳ(−). The regression coefficient in coded units is half the effect.

```formula
Effect(A) = ȳ(A+) − ȳ(A−)          Coefficient(A) = Effect(A) / 2   (coded −1/+1 units)
```
**Example:** in a 2² design with yields (A−,B−) = 60, (A+,B−) = 72, (A−,B+) = 54 and (A+,B+) = 68:
- Effect A = (72 + 68)/2 − (60 + 54)/2 = 70 − 57 = **+13**.
- Effect B = (54 + 68)/2 − (60 + 72)/2 = 61 − 66 = **−5**.

Interpret main effects with caution when large interactions exist ([[Interaction Effect]]).

## Relationships

- **is part of**: [[DOE Fundamentals & Planning]]
- **is related to**: [[Effect Estimation (Contrasts & Yates)]], [[Full Factorial Design (2ᵏ)]], [[Interaction Effect]], [[Main Effects Plot]]
- **is a prerequisite for**: [[Full Factorial Design (2ᵏ)]]
