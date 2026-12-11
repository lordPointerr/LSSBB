---
id: line_balancing
type: Tool
domain: "Lean Enterprise & Lean Tools"
aliases: ["Operator balancing", "workload balancing", "balance efficiency"]
tags: [lssbb/Tool, domain/lean_enterprise, phase/improve]
bok: "ASQ CSSBB VII.B"
---
# Line Balancing

> Distributing work elements among stations or operators so that each workload is as equal as possible and no greater than takt time. It minimizes the number of operators, idle time and bottlenecks.

```formula
Minimum operators = ⌈ Total work content / Takt time ⌉
Balance efficiency = Total work content / (Number of operators × Takt time) × 100%
(alternatively ÷ (operators × max station time) for the realized line)
```
### Steps
1. Measure the work elements ([[Time Study (Time Observation)]]) and their precedence constraints.
2. Compute takt and the minimum number of operators.
3. Assign elements to operators so that each load is at most takt (fill each operator up to takt; leave the remainder for the last operator, who becomes a candidate for kaizen).
4. Visualize with a [[Yamazumi Chart]], remove waste in the elements, and re-balance.


> [!example] Computed worked example: Takt time, line balancing and yamazumi charts for an assembly line

> **Takt time** = available time / demand = 27,000 s / 450 units = **60 s per unit**.
>
> | Element | Current time (s) | After kaizen (s) | Type |
> | :--- | ---: | ---: | :--- |
> | E1 Load housing | 12 | 12 | NVA / BVA |
> | E2 Insert bearing | 18 | 18 | VA |
> | E3 Press bearing | 14 | 14 | VA |
> | E4 Insert shaft | 16 | 16 | VA |
> | E5 Fasten 4 screws | 32 | 24 | VA |
> | E6 Attach cover | 20 | 20 | VA |
> | E7 Route wire harness | 28 | 28 | VA |
> | E8 Connect sensor | 15 | 15 | VA |
> | E9 Apply label | 8 | 8 | NVA / BVA |
> | E10 Function test | 40 | 30 | NVA / BVA |
> | E11 Visual inspection | 12 | 12 | NVA / BVA |
> | E12 Pack | 25 | 18 | NVA / BVA |
> | **Total work content** | **240** | **215** |  |
>
> |  | Current line | Future line |
> | :--- | :--- | :--- |
> | Operators | 5 | 4 |
> | Theoretical minimum operators = ⌈work content / takt⌉ | 4 | 4 |
> | Operator loads (s) | 30 · 62 · 48 · 63 · 37 | 60 · 44 · 51 · 60 |
> | Bottleneck (max load) vs takt | 63 s > 60 s: **cannot meet demand** | 60 s ≤ 60 s |
> | Balance efficiency = work content / (operators × takt) | 80% | **90%** |
>
> **Story:** the current line has two operators above takt, so it misses demand and uses overtime, while two others wait. Kaizen on three elements (power driver with auto-feed, a test fixture, a packaging redesign) removes 25 s of work. Re-balancing the sequential elements to takt then needs only **4 operators** (one person is freed for other work), and every load is at or below takt.
>
> ![[takt_line_balance_45.svg]]
> *Yamazumi (stacked work) charts. Bars above the takt line are bottlenecks.*


## Relationships

- **is part of**: [[Flow, Pull & Leveling]]
- **uses**: [[Takt Time]], [[Time Study (Time Observation)]], [[Yamazumi Chart]]
- **is related to**: [[Constraint & Bottleneck]], [[Cycle Time]], [[Standard Work (Standardized Work)]], [[Standard Work Combination Sheet]], [[Takt Time]], [[Time Study (Time Observation)]], [[Waste of Waiting]]
- **requires (prerequisite)**: [[Cycle Time]], [[Takt Time]], [[Time Study (Time Observation)]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Cellular Manufacturing (Work Cells)]], [[Continuous (One-Piece) Flow]]
- **has subtype**: [[Yamazumi Chart]]
