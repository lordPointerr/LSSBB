---
id: special_cause_variation
type: Concept
domain: "Foundations & Philosophy"
aliases: ["Assignable cause", "exceptional variation", "unnatural variation", "signal"]
tags: [lssbb/Concept, domain/foundations]
---
# Special Cause Variation

> Variation caused by specific, identifiable events outside the normal process, such as a broken tool, a new supplier lot, an untrained operator or a power surge. It shows up on control charts as points outside the limits or non-random patterns.

### How to recognize it
On a [[Control Chart]] (see [[Western Electric Rules]] and [[Nelson Rules]]):

- a point beyond the 3σ control limits;
- a run of 7–9 points on one side of the centre line (a shift);
- 6–7 points steadily increasing or decreasing (a trend);
- other non-random patterns: cycles, stratification, mixtures.

### How to respond
1. **Investigate immediately.** The trail is warmest right after the signal. Use the [[Out-of-Control Action Plan (OCAP)|out-of-control action plan]].
2. Find the assignable cause (what changed? check the 6Ms and the log book).
3. Remove it if it is harmful. If it is beneficial, build it into the process.
4. Prevent recurrence, then recompute the control limits only if the process has fundamentally changed.

### Example
A filling line's weight chart shows 8 consecutive points above the centre line starting Tuesday 14:00. Investigation finds a new density lot of the product. Changing the volumetric setpoint for that lot restores the centring, and the [[Control Plan]] now requires a density check at every lot change.

## Relationships

- **is part of**: [[Variation & Process Thinking]]
- **detects**: [[Process Stability (Statistical Control)]]
- **is related to**: [[Control Chart]], [[Out-of-Control Action Plan (OCAP)]], [[Outliers]], [[Process Stability (Statistical Control)]], [[Variation]], [[Western Electric Rules]]
- **was developed / popularized by**: [[Walter A. Shewhart]]
- **contrasts with**: [[Common Cause Variation]]
- **is detected by**: [[Control Chart]], [[Nelson Rules]], [[Statistical Process Control (SPC)]], [[Western Electric Rules]]
- **is a prerequisite for**: [[Control Chart]]
- **is illustrated by**: [[Space Shuttle Columbia and Normalization of Deviance (2003)]]
