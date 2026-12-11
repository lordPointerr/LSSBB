---
id: availability
type: Metric
domain: "Design for Six Sigma (DFSS)"
aliases: ["Inherent availability", "operational availability", "uptime"]
tags: [lssbb/Metric, domain/dfss, phase/measure, phase/improve]
---
# Availability

> The proportion of time a system is in a functioning condition. Inherent availability A = MTBF ÷ (MTBF + MTTR); operational availability also includes logistics and administrative delays.

```formula
Aᵢ (inherent) = MTBF / (MTBF + MTTR)        A₀ (operational) = MTBM / (MTBM + MDT)
```
**Example:** MTBF = 500 h and MTTR = 5 h give Aᵢ = 500/505 = **99.0%**. Halving MTTR to 2.5 h gives 99.5%. Doubling MTBF to 1,000 h gives 99.5% too. Both levers matter, so choose the cheaper one.

OEE's availability factor is related, but it also counts setups and other planned-time losses ([[Overall Equipment Effectiveness (OEE)]]).

## Relationships

- **is part of**: [[Reliability Engineering Basics]]
- **uses**: [[MTBF - MTTF]], [[MTTR (Mean Time to Repair)]]
- **is related to**: [[Design for Maintainability - Serviceability]], [[MTBF - MTTF]], [[MTTR (Mean Time to Repair)]], [[Overall Equipment Effectiveness (OEE)]], [[Reliability]]
- **is used in**: [[Improve Phase]], [[Measure Phase]]
