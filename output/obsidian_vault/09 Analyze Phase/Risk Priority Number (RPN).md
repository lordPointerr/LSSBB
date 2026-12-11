---
id: rpn
type: Metric
domain: "Analyze Phase"
aliases: ["RPN", "risk priority number", "S x O x D"]
tags: [lssbb/Metric, domain/analyze, phase/analyze, phase/improve, phase/control]
---
# Risk Priority Number (RPN)

> The traditional FMEA prioritization metric, RPN = Severity × Occurrence × Detection (range 1–1000). It is simple but flawed: different risk profiles can share the same RPN, and it under-weights severity. The AIAG-VDA approach replaces it with Action Priority.

```formula
RPN = S × O × D
```
### Limitations
- **Same RPN, very different risk:** (S = 10, O = 2, D = 5) and (S = 2, O = 10, D = 5) both give 100. The first is a possible safety failure; the second is a frequent minor annoyance.
- The ratings are **ordinal**, so multiplying them is mathematically questionable. Only 120 distinct RPN values exist between 1 and 1000.
- **Thresholds** ("act if RPN > 100") encourage gaming the ratings just under the line.

### Good practice when RPN is still used
Address every S = 9–10 first. Then look at the combination of S and O (criticality). Then the RPN ranking. Always re-rate after actions to show the risk reduction.

## Relationships

- **is part of**: [[Failure Mode & Effects Analysis]]
- **is a type of**: [[Failure Mode and Effects Analysis (FMEA)]]
- **uses**: [[Detection (D)]], [[Occurrence (O)]], [[Severity (S)]]
- **contrasts with**: [[Action Priority (AP)]]
- **requires (prerequisite)**: [[Detection (D)]], [[Occurrence (O)]], [[Severity (S)]]
- **is used in**: [[Analyze Phase]], [[Control Phase]], [[Improve Phase]]
- **is used by**: [[Failure Mode and Effects Analysis (FMEA)]]
- **is a prerequisite for**: [[Action Priority (AP)]]
