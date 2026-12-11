---
id: drum_buffer_rope
type: Tool
domain: "Lean Enterprise & Lean Tools"
aliases: ["DBR", "simplified DBR", "S-DBR", "buffer management"]
tags: [lssbb/Tool, domain/lean_enterprise, phase/improve]
---
# Drum-Buffer-Rope (DBR)

> TOC's scheduling method. The constraint (drum) sets the pace; a time buffer before the constraint (and before shipping) protects it from upstream disruptions; and the rope releases raw material into the system only in step with the drum, which limits WIP.

- **Drum:** a detailed schedule at the constraint only.
- **Buffer:** a time buffer (not just inventory). Work arrives at the constraint a planned time ahead of its scheduled start. **Buffer management** watches buffer penetration in green, yellow and red zones to expedite and to find recurring disruptions.
- **Rope:** material release = constraint schedule − buffer time.

**DBR vs kanban:** both are pull-like WIP control systems. DBR controls WIP for the whole system relative to one constraint, which suits unbalanced, high-variability environments. Kanban controls WIP link by link, which suits balanced, repetitive flow.

## Relationships

- **is part of**: [[Theory of Constraints]]
- **is a type of**: [[Theory of Constraints (TOC)]]
- **is related to**: [[CONWIP (Constant Work in Process)]], [[Constraint & Bottleneck]], [[Five Focusing Steps (POOGI)]], [[Kanban]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Theory of Constraints (TOC)]]
