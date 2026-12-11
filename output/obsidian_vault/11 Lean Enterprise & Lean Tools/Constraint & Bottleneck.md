---
id: constraint_bottleneck
type: Concept
domain: "Lean Enterprise & Lean Tools"
aliases: ["Bottleneck", "constraint", "bottleneck analysis", "capacity constraint resource"]
tags: [lssbb/Concept, domain/lean_enterprise]
bok: "ASQ CSSBB VII.B.4"
---
# Constraint & Bottleneck

> A constraint is anything that limits a system's performance relative to its goal. It may be physical (a bottleneck resource whose capacity is at or below demand), market (insufficient demand) or policy (rules, measures, behaviours). The bottleneck determines system throughput.

### Finding the bottleneck
- WIP accumulates in front of it; downstream steps are starved.
- It has the highest utilization, or the longest cycle time relative to takt.
- Overtime and expediting concentrate there.
- In VSMs and yamazumi charts, the bar above takt.

### Goldratt's sayings
- *An hour lost at the bottleneck is an hour lost for the entire system.*
- *An hour saved at a non-bottleneck is a mirage.*

**Policy constraints** (batch-size rules, efficiency metrics that reward overproduction, monthly sales incentives that create end-of-month surges) are often the real limitations, and the cheapest to remove.

## Relationships

- **is part of**: [[Theory of Constraints]]
- **is related to**: [[Cycle Time]], [[Drum-Buffer-Rope (DBR)]], [[Five Focusing Steps (POOGI)]], [[Line Balancing]], [[Overall Equipment Effectiveness (OEE)]], [[Theory of Constraints (TOC)]], [[Throughput Accounting]], [[Throughput]]
- **is illustrated by**: [[Southwest Airlines' 10-Minute Turn (1972)]]
