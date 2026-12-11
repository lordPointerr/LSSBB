---
id: randomization
type: Concept
domain: "Improve Phase"
aliases: ["Random run order", "randomize"]
tags: [lssbb/Concept, domain/improve]
bok: "ASQ CSSBB VII.A.2"
---
# Randomization

> Running experimental trials (or assigning treatments to units) in a random order, so that uncontrolled, lurking variables (drift, temperature, operator fatigue) are spread randomly across the treatments instead of being confounded with them. This is Fisher's key principle for valid causal inference.

**Example of why it matters:** a machine warms up during the day. If all "low temperature" runs are done in the morning and all "high" runs in the afternoon, the temperature effect is hopelessly confounded with warm-up. Random order breaks this link.

**Limits:** when some factors are hard to change (for example furnace temperature), complete randomization may be impractical. Use a [[Split-Plot Design]] and analyze it correctly, rather than secretly not randomizing.

> "Block what you can, randomize what you cannot." (an aphorism usually attributed to George Box)

## Relationships

- **is part of**: [[DOE Fundamentals & Planning]]
- **was developed / popularized by**: [[Sir Ronald A. Fisher]]
- **is related to**: [[1935 · Fisher's The Design of Experiments]], [[Blocking]], [[Replication]], [[Split-Plot Design]], [[The Lady Tasting Tea (Fisher's Experiment)]]
- **is used by**: [[Completely Randomized Design (CRD)]], [[Design of Experiments (DOE)]], [[Full Factorial Design (2ᵏ)]]
- **is a prerequisite for**: [[Design of Experiments (DOE)]]
- **contrasts with**: [[Replication]]
- **is illustrated by**: [[The Lady Tasting Tea (Fisher's Experiment)]]
