---
id: process_cycle_efficiency
type: Metric
domain: "Measure Phase"
aliases: ["PCE", "value-added ratio", "flow efficiency"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/control]
bok: "ASQ CSSBB V.A.1"
---
# Process Cycle Efficiency (PCE)

> The ratio of value-added time to total lead time, showing how much of the time a unit spends in the process actually adds value. Unimproved processes often score well under 10%.

```formula
PCE = Value-added time ÷ Total lead time × 100%
```
**Example:** a purchase-requisition process has a lead time of 10 working days (4,800 working minutes) and 45 minutes of value-added work, so PCE = 45 ÷ 4,800 ≈ **0.9%**. Doubling the speed of the value-added work would barely change the lead time. Removing queues, approvals and handoffs would.

Lean practitioners commonly treat a PCE above about 25% as excellent for many processes. Very high PCE is rare, except in continuous flow.

## Relationships

- **is part of**: [[Process Flow Metrics]]
- **uses**: [[Lead Time]], [[Touch Time]]
- **is related to**: [[Lead Time]], [[Little's Law]], [[Touch Time]], [[Value Stream Map (VSM)]], [[Value-Added vs Non-Value-Added Activities]], [[Waste Analysis]]
- **requires (prerequisite)**: [[Lead Time]], [[Value-Added vs Non-Value-Added Activities]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Example Project 3- Reducing Emergency Department Waiting (Healthcare Lean Six Sigma)]], [[Value Stream Map (VSM)]]
