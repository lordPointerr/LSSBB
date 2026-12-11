---
id: continuous_flow
type: Tool
domain: "Lean Enterprise & Lean Tools"
aliases: ["One-piece flow", "single-piece flow", "flow production", "make one move one"]
tags: [lssbb/Tool, domain/lean_enterprise, phase/improve]
bok: "ASQ CSSBB VII.B.2"
---
# Continuous (One-Piece) Flow

> Moving products or work items one at a time (or in very small, consistent batches) through a sequence of processes without stopping, with each step making just what the next step needs. It minimizes lead time, WIP and the delay in finding defects.

### Batch-and-queue vs one-piece flow
3 steps, each taking 1 minute per unit, for an order of 10 units:

| | Batch of 10 | One-piece flow |
|---|---|---|
| First unit finished | 21 min | **3 min** |
| Whole order finished | 30 min | **12 min** |
| WIP between steps | Up to 10 | 0–1 |
| Defect found at step 3 means... | up to 10 bad units already made | 1 unit |

### Prerequisites
Stable, capable processes (TPM, SPC), short changeovers ([[SMED (Single-Minute Exchange of Die)]]), work balanced to takt ([[Line Balancing]]), co-located steps ([[Cellular Manufacturing (Work Cells)|cells]]), and multi-skilled people. Where continuous flow is impossible (shared resources, long setups, distant suppliers), use **pull** with [[Supermarket (Pull System Store)|supermarkets]] or [[FIFO Lane|FIFO lanes]].

## Relationships

- **is part of**: [[Flow, Pull & Leveling]]
- **uses**: [[Cellular Manufacturing (Work Cells)]], [[Line Balancing]], [[Takt Time]]
- **reduces / eliminates**: [[Waste of Inventory]], [[Waste of Overproduction]], [[Waste of Waiting]]
- **is related to**: [[1913 · Ford's moving assembly line]], [[Batch Size Reduction]], [[Takt Time]], [[The Five Lean Principles]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Cellular Manufacturing (Work Cells)]], [[Just-in-Time (JIT)]], [[Lean]]
- **is illustrated by**: [[Ford's Highland Park Assembly Line (1913–1914)]]
