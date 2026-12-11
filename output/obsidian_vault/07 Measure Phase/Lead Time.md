---
id: lead_time
type: Metric
domain: "Measure Phase"
aliases: ["Throughput time", "flow time", "production lead time", "order-to-delivery time", "turnaround time"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/analyze, phase/control]
bok: "ASQ CSSBB V.A.1"
---
# Lead Time

> The total elapsed time for one unit or request to move through the entire process, from customer order (or start) to delivery (or finish), including all waiting. Customers experience lead time, not processing time.

- **Customer lead time:** order placed → order received.
- **Production lead time (VSM):** sum of the waiting times at each inventory point (inventory ÷ daily demand, in days) plus the processing times.
- In most processes, **waiting dominates**: value-added time is often a small fraction of lead time ([[Process Cycle Efficiency (PCE)]]).
- Lead time is linked to WIP by [[Little's Law|Little's Law]]: lead time = WIP ÷ throughput. Reducing WIP and batch sizes is the fastest way to cut lead time.

**Example (VSM):** raw-material stock 5 days, WIP before welding 2 days, WIP before paint 1.5 days, finished goods 4 days. Processing times total 6 minutes. Production lead time ≈ 12.5 days, with 6 minutes of value-added time.

## Relationships

- **is part of**: [[Process Flow Metrics]]
- **is related to**: [[Little's Law]], [[Process Cycle Efficiency (PCE)]], [[Touch Time]], [[Value Stream Map (VSM)]], [[Waste of Waiting]], [[Work in Process (WIP)]]
- **is used in**: [[Analyze Phase]], [[Control Phase]], [[Measure Phase]]
- **contrasts with**: [[Cycle Time]]
- **is used by**: [[Little's Law]], [[Process Cycle Efficiency (PCE)]], [[Value Stream Map (VSM)]]
- **is a prerequisite for**: [[Kanban]], [[Little's Law]], [[Process Cycle Efficiency (PCE)]], [[Value Stream Map (VSM)]]
