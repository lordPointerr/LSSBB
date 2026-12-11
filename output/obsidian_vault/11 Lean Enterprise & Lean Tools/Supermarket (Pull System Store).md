---
id: supermarket
type: Tool
domain: "Lean Enterprise & Lean Tools"
aliases: ["Supermarket pull", "kanban supermarket", "store"]
tags: [lssbb/Tool, domain/lean_enterprise, phase/improve]
---
# Supermarket (Pull System Store)

> A controlled store of a fixed amount of standard inventory placed between two processes that cannot be linked by continuous flow. The downstream process withdraws what it needs, and the upstream process replenishes only what was taken.

Ohno said he was inspired by American supermarkets, where shelves are restocked only as customers take goods.

**When to use it:** between processes with different cycle times or batch requirements (a press feeding several assembly lines), at shared resources, or for distant suppliers.

**Design:** a fixed location per part number, maximum and minimum quantities, a visual status, FIFO rotation, a kanban loop for replenishment.

**VSM icon:** a sideways "E" shape (open-ended shelves).

## Relationships

- **is part of**: [[Flow, Pull & Leveling]]
- **uses**: [[Kanban]]
- **is related to**: [[FIFO Lane]], [[Pacemaker Process]], [[Push vs Pull Systems]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Kanban]]
