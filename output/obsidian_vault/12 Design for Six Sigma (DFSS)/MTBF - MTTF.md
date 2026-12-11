---
id: mtbf
type: Metric
domain: "Design for Six Sigma (DFSS)"
aliases: ["MTBF", "MTTF", "mean time between failures", "mean time to failure"]
tags: [lssbb/Metric, domain/dfss, phase/measure, phase/improve]
---
# MTBF / MTTF

> Mean time between failures (MTBF, for repairable systems) or mean time to failure (MTTF, for non-repairable items): the average operating time between or before failures. For a constant failure rate MTBF = 1/λ, but it is not the "expected life" of an individual unit.

```formula
MTBF = Total operating time / Number of failures        (constant λ:  MTBF = 1/λ)
```
**Example:** 50 units run 2,000 h each (100,000 h) with 4 failures, so MTBF = **25,000 h**. For a 1,000-hour mission, R = e^(−1000/25000) = **0.961**.

**Common misconception:** MTBF = 25,000 h does **not** mean units last about 25,000 h. With a constant failure rate, only e⁻¹ ≈ 37% survive to the MTBF, and wear-out may occur much earlier or later. Use the B10 life or the full reliability function for life claims.

## Relationships

- **is part of**: [[Reliability Engineering Basics]]
- **is related to**: [[Availability]], [[Exponential Distribution]], [[Failure Rate (Hazard Rate)]], [[MTTR (Mean Time to Repair)]], [[Planned (Preventive & Predictive) Maintenance]], [[Reliability]], [[Total Productive Maintenance (TPM)]]
- **is used in**: [[Improve Phase]], [[Measure Phase]]
- **is used by**: [[Availability]]
