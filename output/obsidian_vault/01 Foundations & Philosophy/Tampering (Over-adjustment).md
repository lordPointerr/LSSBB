---
id: tampering
type: Concept
domain: "Foundations & Philosophy"
aliases: ["Over-adjustment", "overcontrol", "knob twiddling"]
tags: [lssbb/Concept, domain/foundations]
---
# Tampering (Over-adjustment)

> Adjusting a stable process in response to common-cause variation, as if each deviation were a signal. Tampering increases variation; in Deming's funnel experiment, compensating adjustments roughly double the variance.

### Examples of tampering
- An operator re-centres a machine after every part that is a bit above or below nominal.
- A manager changes staffing every week based on last week's (random) volume.
- Sales targets are "corrected" monthly after normal fluctuations.
- Policies are rewritten after every single complaint.

### Why it hurts
When the deviations are random, an adjustment equal to the last deviation adds a new independent random error. For Rule 2 of the [[Deming's Funnel Experiment]], Var(new) = 2σ², so σ grows by √2 ≈ 41%.

### The cure
- Use a [[Control Chart]]: act only on signals ([[Special Cause Variation]]).
- Reduce common-cause variation through a structured project.
- Feedback control can be legitimate (for example, compensating for known tool wear), but it should be designed with engineering process control logic, not done by instinct.

## Relationships

- **is part of**: [[Variation & Process Thinking]]
- **is related to**: [[Common Cause Variation]], [[Deming's Funnel Experiment]], [[Statistical Process Control (SPC)]]
- **is illustrated by**: [[Deming's Funnel Experiment]]
