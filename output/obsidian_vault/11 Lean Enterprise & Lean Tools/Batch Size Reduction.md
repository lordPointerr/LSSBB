---
id: batch_size_reduction
type: Concept
domain: "Lean Enterprise & Lean Tools"
aliases: ["Small lots", "lot size reduction", "EOQ", "economic order quantity"]
tags: [lssbb/Concept, domain/lean_enterprise, phase/improve]
---
# Batch Size Reduction

> Lowering the quantity processed or moved at once, which cuts lead time, WIP, defect exposure and response time. It is made economical by reducing setup and transaction costs (SMED, automation), which shifts the classic economic order quantity trade-off.

```formula
EOQ = √( 2 D S / H )      D = annual demand, S = setup (ordering) cost, H = holding cost per unit per year
```
**Insight:** EOQ treats setup cost S as fixed. Lean attacks S. Cutting setup cost by 75% (S/4) halves the economic batch size (√(1/4) = 1/2), and with further SMED, batches can approach one.

**Example:** D = 12,000/yr, S = $200 per setup, H = $6/unit/yr gives EOQ = √(2 × 12,000 × 200 / 6) = **894 units**. After SMED, S = $25 gives EOQ = **316 units**, which roughly divides cycle stock by 2.8.

## Relationships

- **is part of**: [[Flow, Pull & Leveling]]
- **uses**: [[SMED (Single-Minute Exchange of Die)]]
- **is related to**: [[Continuous (One-Piece) Flow]], [[Heijunka (Production Leveling)]], [[Little's Law]], [[SMED (Single-Minute Exchange of Die)]], [[Waste of Inventory]]
- **is used in**: [[Improve Phase]]
- **is illustrated by**: [[SMED at Toyota- 4 Hours to 3 Minutes (1969)]]
