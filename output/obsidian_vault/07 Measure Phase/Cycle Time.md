---
id: cycle_time
type: Metric
domain: "Measure Phase"
aliases: ["C/T", "cycle time", "processing time", "operator cycle time"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/analyze, phase/improve]
bok: "ASQ CSSBB V.A.1 · IASSC 1.2"
---
# Cycle Time

> The time between completions of consecutive units at a process step, or the time to complete one unit there (definitions vary). Compared with takt time to see whether a step can keep pace with demand. Always define it operationally.

### Several meanings exist, so define which one you use
| Usage | Definition | Typical context |
|---|---|---|
| **Lean / VSM (Rother & Shook)** | How often a unit is completed by a process step, as timed by observation | Value stream maps, line balancing |
| **Operator / machine cycle time** | Time for one operator or machine to complete all its work elements for one unit | Standard work, yamazumi |
| **Transactional / "end-to-end cycle time"** | Total elapsed time from start to finish of an item (really the flow or [[Lead Time|lead time]]) | Service and office processes |

### Rules
- To meet demand, each step's cycle time must be ≤ [[Takt Time|takt time]], with some margin for variation.
- The **slowest step's** cycle time sets the line's maximum output: the bottleneck ([[Constraint & Bottleneck]]).
- Measure several cycles ([[Time Study (Time Observation)]]) and report the variation (mean and range or σ), not just one value.

**Example:** in a 4-station line, the measured average cycle times are 38, 52, 41 and 35 s, and takt is 45 s. Station 2 (52 s) cannot meet demand and is the bottleneck. Rebalance its work elements ([[Line Balancing]]) or reduce them (kaizen).

## Relationships

- **is part of**: [[Process Flow Metrics]]
- **contrasts with**: [[Lead Time]], [[Takt Time]]
- **is related to**: [[Constraint & Bottleneck]], [[Line Balancing]], [[Little's Law]], [[Time Study (Time Observation)]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]], [[Measure Phase]]
- **is a prerequisite for**: [[Line Balancing]]
- **is illustrated by**: [[Ford's Highland Park Assembly Line (1913–1914)]]
