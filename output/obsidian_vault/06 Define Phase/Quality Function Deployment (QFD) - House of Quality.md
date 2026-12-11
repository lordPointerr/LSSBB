---
id: qfd
type: Tool
domain: "Define Phase"
aliases: ["QFD", "House of Quality", "HOQ", "four-phase QFD"]
tags: [lssbb/Tool, domain/define, phase/define, phase/improve]
bok: "ASQ CSSBB IV.A.3, IX"
---
# Quality Function Deployment (QFD) / House of Quality

> A structured planning method, developed by Yoji Akao, that translates customer requirements (WHATs) into technical requirements (HOWs) through a relationship matrix (the House of Quality), producing prioritized, measurable design targets. It can cascade through four phases from product planning to production.

### The House of Quality: rooms
1. **Customer requirements (WHATs)** with **importance** ratings (1–5), from VOC.
2. **Technical requirements (HOWs):** measurable design characteristics.
3. **Relationship matrix:** strength of each WHAT–HOW relationship (9 strong, 3 moderate, 1 weak, blank none).
4. **Roof (correlation matrix):** synergies (+) and conflicts (−) between HOWs.
5. **Planning matrix / competitive assessment:** customer ratings of you vs competitors, target levels, sales points.
6. **Technical priorities:** Σ (importance × relationship) for each HOW, plus targets and technical benchmarks.

### Worked example: a takeaway coffee cup
| WHAT (importance) | Insulation (R-value) | Outer surface temp | Lid opening design | Material cost |
|---|---|---|---|---|
| Keeps coffee hot (5) | 9 | 3 | 3 | 1 |
| Doesn't burn hand (4) | 9 | 9 | – | 1 |
| Drink without spilling (3) | – | – | 9 | – |
| Cheap (2) | 3 | 1 | 1 | 9 |
| **Technical importance** | 5·9+4·9+2·3 = **87** | 15+36+2 = **53** | 15+27+2 = **44** | 5+4+18 = **27** |
| **Relative weight** | **41%** | 25% | 21% | 13% |

Insulation is the key design lever. The roof shows a conflict between insulation and cost (−), which must be resolved, for example with a double-wall paper design.

### Four-phase QFD
Product planning (customer → design requirements) → part deployment (design → part characteristics) → process planning (part characteristics → process parameters) → production planning (process parameters → control plans). The HOWs of each house become the WHATs of the next.

**Pitfalls:** houses that grow too large (keep it focused); invented relationships without data; no follow-through into specifications.

## Relationships

- **is part of**: [[Voice of the Customer]]
- **was developed / popularized by**: [[Yoji Akao]]
- **uses**: [[Kano Model]], [[Matrix Diagram]], [[Voice of the Customer (VOC)]]
- **is related to**: [[Axiomatic Design]], [[DMADV]], [[Design for Cost (Target Costing, Value Engineering)]], [[Design for Six Sigma (DFSS)]], [[Functional Requirements (FRs)]], [[Matrix Diagram]], [[Pugh Concept Selection Matrix]]
- **requires (prerequisite)**: [[Critical to Quality (CTQ)]], [[Matrix Diagram]], [[Voice of the Customer (VOC)]]
- **is used in**: [[Define Phase]], [[Improve Phase]]
- **receives input from**: [[Kano Model]], [[Voice of the Customer (VOC)]]
- **is used by**: [[DMADV]]
