---
id: kanban
type: Tool
domain: "Lean Enterprise & Lean Tools"
aliases: ["Kanban card", "kanban system", "e-kanban", "two-bin system"]
tags: [lssbb/Tool, domain/lean_enterprise, phase/improve, phase/control]
bok: "ASQ CSSBB VII.B.2 · IASSC 5.1"
---
# Kanban

> A visual signal (card, bin, electronic message) that authorizes production or withdrawal of a specific quantity of a specific item when the downstream process consumes it. It is the main mechanism of pull systems and caps work in process.

### Types
- **Withdrawal (conveyance) kanban:** authorizes moving parts from the supermarket to the user.
- **Production kanban:** authorizes the upstream process to make a quantity.
- **Signal kanban:** for batch processes such as presses (a triangle kanban triggers a batch at a reorder point).
- **Supplier kanban,** e-kanban, and the **two-bin system** (when one bin empties, it is the signal to refill while the second bin is used).

### Ohno's six rules of kanban
1. The downstream process withdraws exactly the items and quantities indicated by the kanban.
2. The upstream process produces exactly the items, quantities and sequence indicated.
3. Nothing is made or moved without a kanban.
4. A kanban is always attached to the goods.
5. Defective parts are never sent downstream (100% defect-free).
6. Reduce the number of kanbans gradually, to expose and solve problems.

### Sizing
```formula
Number of kanbans N = D × L × (1 + SS) / C
D = demand per time unit, L = replenishment lead time, SS = safety factor, C = container quantity
```

**Kanban in knowledge work:** visual boards with WIP limits per column, used for software and service teams.


> [!example] Computed worked example: Sizing a kanban loop, and checking it by simulation

> | Input | Value |
> | :--- | ---: |
> | Demand D | 480 units/day (8-hour day) |
> | Replenishment lead time L (queue + make + move) | 0.5 day |
> | Safety factor | 10% |
> | Container quantity C | 40 units |
>
> **N = D × L × (1 + SS) / C = 480 × 0.5 × 1.10 / 40 = 6.60 → 7 kanbans** (round up). The maximum inventory in the loop is 7 × 40 = 280 units.
>
> | Simulation: 72 h of Poisson demand (mean 60/h), replenishment 4 h after a container empties | 7 kanbans | 8 kanbans |
> | :--- | ---: | ---: |
> | Lowest on-hand stock | 0 | 27 |
> | Units short (stock-out) | 14 | 0 |
> | Share of demand not met | 0.33% | 0.00% |
> | Average on-hand inventory | 29 | 68 |
>
> **Interpretation:** the formula's 10% safety factor is thin for hour-to-hour demand swings this large. One extra card trades about 40 more units of inventory for fewer stock-outs. Size the safety factor from the observed demand variability, and treat any shortage as a problem to solve (smooth the demand with heijunka, shorten L).
>
> **Lean lever:** halving the lead time (for example through SMED at the supplying process, L = 0.25 day) gives N = 4 kanbans. The loop then holds 160 units instead of 280, cutting the loop inventory roughly in half with the same protection.
>
> ![[kanban_sizing_44.svg]]


## Relationships

- **is part of**: [[Flow, Pull & Leveling]]
- **was developed / popularized by**: [[Taiichi Ohno]], [[Toyota Motor Corporation]]
- **uses**: [[Supermarket (Pull System Store)]]
- **is a type of**: [[Push vs Pull Systems]]
- **reduces / eliminates**: [[Waste of Inventory]], [[Waste of Overproduction]]
- **is related to**: [[CONWIP (Constant Work in Process)]], [[Drum-Buffer-Rope (DBR)]], [[Heijunka (Production Leveling)]], [[Just-in-Time (JIT)]], [[Lean in Services & Office (Lean Office)]], [[Little's Law]], [[Milk Run]], [[Push vs Pull Systems]], [[Solution Generation]], [[Visual Management (Visual Factory)]], [[Waste of Inventory]], [[Waste of Overproduction]], [[Water Spider (Mizusumashi)]], [[Work in Process (WIP)]]
- **requires (prerequisite)**: [[Lead Time]], [[Push vs Pull Systems]]
- **is used in**: [[Control Phase]], [[Improve Phase]]
- **is used by**: [[Just-in-Time (JIT)]], [[Lean]], [[Supermarket (Pull System Store)]], [[Toyota Production System (TPS)]]
- **is an alternative to**: [[CONWIP (Constant Work in Process)]]
