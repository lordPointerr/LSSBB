---
id: planned_maintenance
type: Tool
domain: "Lean Enterprise & Lean Tools"
aliases: ["Preventive maintenance", "PM", "predictive maintenance", "condition-based maintenance", "RCM"]
tags: [lssbb/Tool, domain/lean_enterprise, phase/improve, phase/control]
---
# Planned (Preventive & Predictive) Maintenance

> Maintenance performed according to a plan rather than after failure: preventive maintenance at fixed time or usage intervals, and predictive (condition-based) maintenance triggered by monitored indicators such as vibration, temperature or oil analysis. It is managed with MTBF and MTTR data.

| Strategy | Trigger | Best for |
|---|---|---|
| Breakdown (run-to-failure) | Failure | Cheap, non-critical, redundant items |
| **Preventive** (time / usage) | Calendar or counter | Items with predictable wear-out (Weibull β > 1) |
| **Predictive** (condition-based) | Measured condition crosses a threshold | Critical rotating equipment, expensive failures |
| Reliability-centred maintenance (RCM) | A structured analysis chooses the strategy per failure mode | Complex, safety-critical assets (aviation origin) |

**Key insight from reliability theory:** time-based replacement helps only for wear-out failure modes. For random failures (constant hazard, exponential), replacing a part early does not reduce the failure rate ([[Weibull Analysis (Life Data Analysis)]]).

## Relationships

- **is part of**: [[TPM, OEE & Setup Reduction]]
- **is a type of**: [[Total Productive Maintenance (TPM)]]
- **is related to**: [[Autonomous Maintenance (Jishu Hozen)]], [[Bathtub Curve]], [[Design for Maintainability - Serviceability]], [[MTBF - MTTF]], [[MTTR (Mean Time to Repair)]], [[Reliability]], [[Weibull Analysis (Life Data Analysis)]]
- **is used in**: [[Control Phase]], [[Improve Phase]]
- **is used by**: [[Total Productive Maintenance (TPM)]]
