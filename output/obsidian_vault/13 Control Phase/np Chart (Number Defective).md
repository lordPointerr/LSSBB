---
id: np_chart
type: Chart
domain: "Control Phase"
aliases: ["np chart", "number defective chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
---
# np Chart (Number Defective)

> An attribute control chart for the number of defective units per subgroup when all subgroups have the same size n. Limits are np̄ ± 3√(np̄(1 − p̄)).

```formula
CL = n p̄        UCL/LCL = n p̄ ± 3 √( n p̄ (1 − p̄) )
```
**Example:** 200 units inspected per shift; p̄ = 0.03 gives CL = 6, UCL = 6 + 3√(5.82) = **13.2** and LCL = 6 − 7.2 < 0, so LCL = 0. Operators can plot raw counts without computing percentages.

## Relationships

- **is part of**: [[Control Charts for Attribute Data]]
- **is a type of**: [[Control Chart]]
- **uses**: [[Binomial Distribution]]
- **is an alternative to**: [[p Chart (Proportion Defective)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is related to**: [[Binomial Distribution]], [[Defective]], [[p Chart (Proportion Defective)]]
