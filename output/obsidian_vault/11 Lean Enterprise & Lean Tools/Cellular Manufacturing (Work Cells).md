---
id: cellular_manufacturing
type: Tool
domain: "Lean Enterprise & Lean Tools"
aliases: ["Work cell", "U-shaped cell", "manufacturing cell", "cell layout"]
tags: [lssbb/Tool, domain/lean_enterprise, phase/improve]
---
# Cellular Manufacturing (Work Cells)

> Arranging the equipment and people needed to make a product family close together, often in a U-shape, in process sequence, to enable one-piece flow, flexible staffing to takt, short travel and immediate feedback.

### Why a U-shape?
- The start and end are close, so one operator can handle both the first and last operations (pacing the cell's output to input).
- Operators can cover adjacent stations flexibly: add or remove people as demand (takt) changes.
- Communication and help-chains are easy, and walking is short.

### Steps
1. Choose the **product family** (a product-process matrix or [[Cluster Analysis]]).
2. Compute [[Takt Time]] and work content.
3. Arrange the equipment in sequence. Use right-sized, movable machines rather than "monuments".
4. Design [[Standard Work (Standardized Work)]] and balance the operators ([[Line Balancing]]).
5. Add point-of-use materials ([[Water Spider (Mizusumashi)]] replenishment), visual controls and [[Andon]].

**Chaku-chaku** ("load-load") cells: machines unload automatically, so the operator just loads the next machine while walking the loop.

## Relationships

- **is part of**: [[Flow, Pull & Leveling]]
- **uses**: [[Continuous (One-Piece) Flow]], [[Line Balancing]], [[Standard Work (Standardized Work)]]
- **reduces / eliminates**: [[Waste of Inventory]], [[Waste of Motion]], [[Waste of Transportation]]
- **is related to**: [[3P (Production Preparation Process)]], [[Chaku-Chaku]], [[Cluster Analysis]], [[Spaghetti Diagram]], [[Waste of Transportation]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Continuous (One-Piece) Flow]]
