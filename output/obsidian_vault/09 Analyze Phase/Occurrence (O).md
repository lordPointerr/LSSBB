---
id: occurrence_rating
type: Metric
domain: "Analyze Phase"
aliases: ["Occurrence rating", "O rating", "likelihood"]
tags: [lssbb/Metric, domain/analyze, phase/analyze, phase/improve, phase/control]
---
# Occurrence (O)

> The FMEA rating (typically 1–10) of how likely a cause is to occur, considering the effectiveness of prevention controls. It is based on failure data, process capability or experience; 1 means extremely unlikely or prevented.

### Example scale (in the style of the AIAG FMEA 4th edition PFMEA, 2008)
| Rating | Likelihood | Incidents |
|---|---|---|
| 10 | Very high | ≥ 1 in 10 |
| 9 | High | 1 in 20 |
| 8 | High | 1 in 50 |
| 7 | High | 1 in 100 |
| 6 | Moderate | 1 in 500 |
| 5 | Moderate | 1 in 2,000 |
| 4 | Moderate | 1 in 10,000 |
| 3 | Low | 1 in 100,000 |
| 2 | Low | ≤ 1 in 1,000,000 |
| 1 | Very low | Failure eliminated through preventive control |

The 2019 AIAG-VDA handbook rates occurrence mainly on the **type and effectiveness of prevention controls**, with incident rates as optional supporting data.

## Relationships

- **is part of**: [[Failure Mode & Effects Analysis]]
- **is a type of**: [[Failure Mode and Effects Analysis (FMEA)]]
- **is related to**: [[Cpk (Process Capability Index)]], [[Detection (D)]], [[Severity (S)]]
- **is used in**: [[Analyze Phase]], [[Control Phase]], [[Improve Phase]]
- **is used by**: [[Action Priority (AP)]], [[Failure Mode and Effects Analysis (FMEA)]], [[Risk Priority Number (RPN)]]
- **is a prerequisite for**: [[Risk Priority Number (RPN)]]
