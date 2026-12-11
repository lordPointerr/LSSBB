---
id: throughput
type: Metric
domain: "Measure Phase"
aliases: ["Output rate", "production rate", "capacity"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/analyze]
---
# Throughput

> The rate at which a process produces finished output (units per hour or day). The bottleneck step limits it, and only output that is sold counts as throughput in the Theory of Constraints.

- **Throughput rate** ≈ 1 ÷ bottleneck cycle time (for a balanced, continuously running line).
- **Capacity** is the maximum possible throughput. **Utilization** is actual throughput ÷ capacity.
- In [[Throughput Accounting|TOC]], throughput is the rate at which the system generates *money through sales* (revenue minus truly variable costs). Producing inventory nobody buys is not throughput.
- Raising the throughput of a non-bottleneck step does not raise system throughput ([[Theory of Constraints (TOC)]]).

## Relationships

- **is part of**: [[Process Flow Metrics]]
- **is related to**: [[Constraint & Bottleneck]], [[Little's Law]], [[Overall Equipment Effectiveness (OEE)]], [[Throughput Accounting]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
- **is used by**: [[Little's Law]]
- **is a prerequisite for**: [[Little's Law]]
