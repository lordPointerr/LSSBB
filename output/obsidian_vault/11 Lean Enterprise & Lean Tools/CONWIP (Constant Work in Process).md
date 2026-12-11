---
id: conwip
type: Tool
domain: "Lean Enterprise & Lean Tools"
aliases: ["CONWIP", "constant WIP", "WIP cap"]
tags: [lssbb/Tool, domain/lean_enterprise, phase/improve]
---
# CONWIP (Constant Work in Process)

> A pull system that caps the total WIP in a production line or process. A new job is released only when a finished job leaves, regardless of part number, which makes it simpler than kanban for high-mix environments while keeping lead time controlled.

Introduced by Spearman, Woodruff and Hopp (1990).

**Logic:** with total WIP fixed at W and throughput TH, lead time = W ÷ TH ([[Little's Law]]). Cards are attached to jobs, not to part numbers. Jobs enter in a planned sequence from a backlog.

**Advantages:** works for custom, high-mix work (job shops, offices, software); a single parameter to tune; no inventory of each part number.

**Example:** an engineering change office caps active changes at 30. Throughput is 10 per week, so the lead time is about 3 weeks. Before the cap, 90 changes were active and the lead time was about 9 weeks.

## Relationships

- **is part of**: [[Flow, Pull & Leveling]]
- **is a type of**: [[Push vs Pull Systems]]
- **uses**: [[Little's Law]]
- **is an alternative to**: [[Kanban]]
- **is used in**: [[Improve Phase]]
- **is related to**: [[Drum-Buffer-Rope (DBR)]], [[FIFO Lane]], [[Kanban]], [[Little's Law]], [[Push vs Pull Systems]], [[Work in Process (WIP)]]
