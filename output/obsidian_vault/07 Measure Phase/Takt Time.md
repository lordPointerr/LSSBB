---
id: takt_time
type: Metric
domain: "Measure Phase"
aliases: ["Takt", "tact time", "takt rate"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/improve]
bok: "ASQ CSSBB V.A.1 · IASSC 1.4"
---
# Takt Time

> The pace of customer demand: available production time divided by customer demand for that period. It sets the rhythm at which each step must produce to match demand. Takt is a demand rate, not a measure of how fast the process is.

```formula
Takt time = Net available working time per period ÷ Customer demand per period
```
*Takt* is German for beat or pulse, as in a conductor's baton.

### Example
Two 8-hour shifts, each with a 30-minute lunch and two 10-minute breaks, and a demand of 1,200 units per day:

- available time = 2 × (480 − 30 − 20) = 860 min = 51,600 s;
- **takt = 51,600 ÷ 1,200 = 43 s per unit**.

### Using takt
- Each step's [[Cycle Time|cycle time]] should be ≤ takt.
- Minimum number of operators = total work content ÷ takt (round up). For example, 300 s of work ÷ 43 s = 6.98, so **7 operators** ([[Line Balancing]]).
- Takt changes when demand changes. Rebalance the line, rather than producing to a fixed rate and building inventory.
- **Planned cycle time** (some companies) = takt × uptime factor, to allow for losses.

Takt applies to services too. A call centre receiving 480 calls in an 8-hour day has a takt of 60 s per call, which drives staffing.

## Relationships

- **is part of**: [[Process Flow Metrics]]
- **is related to**: [[Continuous (One-Piece) Flow]], [[Heijunka (Production Leveling)]], [[Line Balancing]], [[Pacemaker Process]], [[Standard Work Combination Sheet]], [[Waste of Overproduction]], [[Yamazumi Chart]]
- **is used in**: [[Improve Phase]], [[Measure Phase]]
- **contrasts with**: [[Cycle Time]]
- **is used by**: [[Continuous (One-Piece) Flow]], [[Heijunka (Production Leveling)]], [[Just-in-Time (JIT)]], [[Line Balancing]], [[Standard Work (Standardized Work)]], [[Value Stream Map (VSM)]]
- **is a prerequisite for**: [[Line Balancing]], [[Value Stream Map (VSM)]]
- **is illustrated by**: [[Ford's Highland Park Assembly Line (1913–1914)]], [[Mumbai's Dabbawalas]]
