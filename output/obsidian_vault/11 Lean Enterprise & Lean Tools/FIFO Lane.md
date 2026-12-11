---
id: fifo_lane
type: Tool
domain: "Lean Enterprise & Lean Tools"
aliases: ["FIFO", "first in first out lane", "sequential pull"]
tags: [lssbb/Tool, domain/lean_enterprise, phase/improve]
---
# FIFO Lane

> A first-in-first-out queue with a maximum capacity between two decoupled processes. Work flows in sequence, and the upstream process stops when the lane is full. It is used where a supermarket is impractical (custom or expensive items).

**Rules:** a strict first-in-first-out order; a maximum quantity (marked on the floor or rack); when full, upstream stops and helps elsewhere or works on improvement; when empty, downstream signals the problem.

**Use:** between a pacemaker and downstream steps, or for custom products that cannot be stocked in a supermarket. **VSM icon:** "FIFO" on a lane with a max quantity.

## Relationships

- **is part of**: [[Flow, Pull & Leveling]]
- **is a type of**: [[Push vs Pull Systems]]
- **is related to**: [[CONWIP (Constant Work in Process)]], [[Pacemaker Process]], [[Supermarket (Pull System Store)]]
- **is used in**: [[Improve Phase]]
