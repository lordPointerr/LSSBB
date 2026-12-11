---
id: action_priority
type: Metric
domain: "Analyze Phase"
aliases: ["AP", "action priority table", "AIAG VDA AP"]
tags: [lssbb/Metric, domain/analyze, phase/analyze, phase/improve, phase/control]
---
# Action Priority (AP)

> The AIAG-VDA (2019) FMEA prioritization method that assigns High, Medium or Low priority from a lookup table of Severity, Occurrence and Detection combinations, giving the most weight to severity, then occurrence, then detection. It replaces the RPN.

| AP | Meaning |
|---|---|
| **High (H)** | Highest priority: the team **must** identify an action to improve prevention and/or detection, or justify and document why current controls are adequate |
| **Medium (M)** | The team **should** identify actions, or justify and document why the controls are adequate |
| **Low (L)** | The team **could** identify actions |

**Logic of the table:** severity dominates. High-severity effects (9–10) tend to be High priority unless occurrence is very low and detection very strong. With equal severity, a lower occurrence lowers the priority more than better detection does, reflecting "prevention before detection". Use the official tables in the handbook for actual ratings.

## Relationships

- **is part of**: [[Failure Mode & Effects Analysis]]
- **is a type of**: [[Failure Mode and Effects Analysis (FMEA)]]
- **uses**: [[Detection (D)]], [[Occurrence (O)]], [[Severity (S)]]
- **is related to**: [[2019 · AIAG-VDA FMEA Handbook]], [[AIAG-VDA FMEA Handbook]], [[AIAG-VDA Seven-Step FMEA Approach]]
- **requires (prerequisite)**: [[Risk Priority Number (RPN)]]
- **is used in**: [[Analyze Phase]], [[Control Phase]], [[Improve Phase]]
- **is used by**: [[Failure Mode and Effects Analysis (FMEA)]]
- **contrasts with**: [[Risk Priority Number (RPN)]]
