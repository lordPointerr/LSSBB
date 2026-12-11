---
id: push_vs_pull
type: Concept
domain: "Lean Enterprise & Lean Tools"
aliases: ["Pull system", "push system", "pull production"]
tags: [lssbb/Concept, domain/lean_enterprise]
bok: "ASQ CSSBB VII.B"
---
# Push vs Pull Systems

> Push systems release work according to a schedule or forecast, regardless of downstream status, so inventory builds up. Pull systems authorize production only when downstream consumption signals a need (kanban, CONWIP), which caps WIP and links production to real demand.

| | Push | Pull |
|---|---|---|
| Trigger | Schedule / forecast (MRP) | Consumption signal |
| WIP | Uncontrolled; grows when downstream is slow | Capped |
| Lead time | Long, variable | Short, predictable ([[Little's Law]]) |
| Reaction to demand change | Slow (re-forecast) | Quick |
| Problems | Hidden by inventory | Exposed (no buffer) |
| Typical use | Long-lead purchases, one-off projects | Repetitive items, replenishment |

**Hybrid systems** are common: schedule only the [[Pacemaker Process]] (push to one point) and pull everything upstream. MRP can plan the materials while kanban controls execution.

## Relationships

- **is part of**: [[Flow, Pull & Leveling]]
- **is related to**: [[CONWIP (Constant Work in Process)]], [[Just-in-Time (JIT)]], [[Kanban]], [[Little's Law]], [[Pacemaker Process]], [[Supermarket (Pull System Store)]], [[The Five Lean Principles]], [[Waste of Overproduction]]
- **has subtype**: [[CONWIP (Constant Work in Process)]], [[FIFO Lane]], [[Kanban]]
- **is a prerequisite for**: [[Kanban]]
