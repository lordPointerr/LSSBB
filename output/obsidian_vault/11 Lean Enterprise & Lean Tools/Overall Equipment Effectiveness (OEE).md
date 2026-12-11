---
id: oee
type: Metric
domain: "Lean Enterprise & Lean Tools"
aliases: ["OEE", "overall equipment effectiveness", "TEEP"]
tags: [lssbb/Metric, domain/lean_enterprise, phase/measure, phase/control]
bok: "ASQ CSSBB VIII.B.1"
---
# Overall Equipment Effectiveness (OEE)

> A measure of how effectively equipment is used during planned production time, OEE = Availability × Performance × Quality. It summarizes losses from downtime, speed and defects. 85% is a commonly cited "world-class" benchmark for discrete manufacturing.

```formula
Availability = Run time / Planned production time
Performance  = (Ideal cycle time × Total count) / Run time
Quality      = Good count / Total count
OEE = A × P × Q  =  (Good count × Ideal cycle time) / Planned production time
TEEP = OEE × (Planned production time / All calendar time)
```
**Benchmarks:** about 90% A × 95% P × 99.9% Q ≈ **85%** is often quoted as world class (from early TPM literature). Many plants measure 40–60% when they first track OEE honestly.

**Use OEE wisely:** focus on **bottleneck** equipment (raising OEE on a non-constraint may just build inventory). Use the loss breakdown, not the single number. Don't compare OEE across different machines as a league table.


> [!example] Computed worked example: OEE calculation and six-big-loss waterfall for one shift

> A press line: 8-hour shift with a 30-minute break gives **450 min** of planned production time. Ideal cycle time = 1.0 min/part. Logged events: breakdown 25 min, changeover 20 min. Output: 360 parts, of which 9 were defective (4 at start-up, 5 in steady state).
>
> | Factor | Formula | Value |
> | :--- | :--- | ---: |
> | Availability | Run time / Planned = (450 − 25 − 20) / 450 = 405/450 | **90.0%** |
> | Performance | (Ideal CT × Total) / Run time = (1.0 × 360) / 405 | **88.9%** |
> | Quality | Good / Total = 351/360 | **97.5%** |
> | **OEE** | A × P × Q | **78.0%** |
> | Check | (Good × Ideal CT) / Planned = 351 × 1.0 / 450 | 78.0% |
>
> | Six big losses | Minutes lost | OEE factor |
> | :--- | ---: | :--- |
> | 1. Breakdowns | 25 | Availability |
> | 2. Setup & adjustment | 20 | Availability |
> | 3. Idling & minor stops (logged micro-stops) | 30 | Performance |
> | 4. Reduced speed | 15 | Performance |
> | 5. Process defects | 5 | Quality |
> | 6. Start-up rejects | 4 | Quality |
> | **Fully productive time** | **351** |  |
>
> **Reading it:** at 78% OEE, about 99 minutes of this shift were lost. The biggest buckets are performance (micro-stops and slow running, 45 min) and availability (breakdown plus changeover, 45 min). SMED on the changeover and root-causing the micro-stops are the first kaizen targets.
>
> ![[oee_example_46.svg]]


## Relationships

- **is part of**: [[TPM, OEE & Setup Reduction]]
- **measures**: [[Total Productive Maintenance (TPM)]]
- **uses**: [[Six Big Losses]]
- **is related to**: [[Availability]], [[Constraint & Bottleneck]], [[Six Big Losses]], [[Throughput]]
- **requires (prerequisite)**: [[Six Big Losses]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Total Productive Maintenance (TPM)]]
- **is illustrated by**: [[Southwest Airlines' 10-Minute Turn (1972)]]
