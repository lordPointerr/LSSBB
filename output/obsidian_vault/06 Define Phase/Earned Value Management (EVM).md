---
id: earned_value_management
type: Tool
domain: "Define Phase"
aliases: ["EVM", "earned value", "SPI", "CPI"]
tags: [lssbb/Tool, domain/define, phase/define]
---
# Earned Value Management (EVM)

> A project control method that compares planned value (PV), earned value (EV, the budgeted cost of work actually done) and actual cost (AC) to measure schedule and cost performance (SV, CV, SPI, CPI) and forecast the final cost.

```formula
SV = EV − PV      SPI = EV / PV      (schedule)
CV = EV − AC      CPI = EV / AC      (cost)
EAC = BAC / CPI   (estimate at completion, if the current cost performance continues)
```
**Example:** BAC = $100k. At month 3: PV = $40k, EV = $32k, AC = $38k.
- SV = −$8k and SPI = 0.80: behind schedule.
- CV = −$6k and CPI = 0.84: over budget.
- EAC = 100 ÷ 0.842 ≈ **$118.8k**.

Most DMAIC projects are tracked by milestones, but EVM is useful for large improvement programmes and DFSS projects with significant budgets.

<!-- ---------------------------------------------------------- M&P tools -->

## Relationships

- **is part of**: [[Project Management Tools]]
- **is related to**: [[Gantt Chart]], [[Project Risk Management]]
- **is used in**: [[Define Phase]]
