---
id: western_electric_rules
type: Concept
domain: "Control Phase"
aliases: ["WE rules", "zone rules", "run rules", "supplementary run rules"]
tags: [lssbb/Concept, domain/control]
bok: "ASQ CSSBB VIII.A.4"
---
# Western Electric Rules

> The zone-based run rules from the Western Electric Statistical Quality Control Handbook (1956) for detecting special causes: 1 point beyond 3σ; 2 of 3 consecutive points beyond 2σ on the same side; 4 of 5 consecutive beyond 1σ on the same side; 8 consecutive points on one side of the centre line.

| Rule | Pattern (same side of the centre line for rules 2–4) | Typical cause |
|---|---|---|
| 1 | One point beyond Zone A (3σ) | A large, sudden special cause |
| 2 | 2 of 3 consecutive points in Zone A or beyond | A shift in the mean |
| 3 | 4 of 5 consecutive points in Zone B or beyond | A smaller sustained shift |
| 4 | 8 consecutive points on one side of the centre line | A sustained shift |

**Trade-off:** each added rule increases sensitivity to small shifts but also increases false alarms. With rule 1 alone the in-control ARL is about 370. With all four rules it falls to about 90. Choose the rules deliberately, and write them into the [[Out-of-Control Action Plan (OCAP)|OCAP]].

## Relationships

- **is part of**: [[SPC Fundamentals]]
- **was developed / popularized by**: [[Western Electric & Bell Telephone Laboratories]]
- **detects**: [[Special Cause Variation]]
- **is related to**: [[1956 · Western Electric SQC Handbook]], [[Average Run Length (ARL)]], [[Control Chart]], [[Nelson Rules]], [[Out-of-Control Action Plan (OCAP)]], [[Special Cause Variation]], [[Western Electric & Bell Telephone Laboratories]]
- **is used by**: [[Statistical Process Control (SPC)]]
