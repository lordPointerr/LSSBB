---
id: wip
type: Metric
domain: "Measure Phase"
aliases: ["WIP", "work in progress", "in-process inventory"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/improve, phase/control]
bok: "ASQ CSSBB V.A.1"
---
# Work in Process (WIP)

> The number of units (or requests) that have entered the process but not yet left it, whether being worked on or waiting. Excess WIP is inventory waste and, by Little's Law, directly lengthens lead time.

**Measure it** by counting the units in the process at several random times (snapshots), or by computing it from arrival and departure logs.

**Why WIP hurts:** longer lead time, cash tied up, hidden defects (found late, in large batches), space, handling, and slow feedback loops.

**Control it** with WIP limits: [[Kanban]], [[CONWIP (Constant Work in Process)]], [[FIFO Lane|FIFO lanes]] with maximum quantities, and smaller batches ([[Batch Size Reduction]]).

## Relationships

- **is part of**: [[Process Flow Metrics]]
- **is related to**: [[CONWIP (Constant Work in Process)]], [[Kanban]], [[Lead Time]], [[Little's Law]], [[Waste of Inventory]], [[Work in Queue (WIQ)]]
- **is used in**: [[Control Phase]], [[Improve Phase]], [[Measure Phase]]
- **has subtype**: [[Work in Queue (WIQ)]]
- **is used by**: [[Little's Law]]
- **is a prerequisite for**: [[Little's Law]]
