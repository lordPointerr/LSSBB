---
id: design_scorecard
type: Tool
domain: "Design for Six Sigma (DFSS)"
aliases: ["Design scorecard", "DFSS scorecard", "capability scorecard"]
tags: [lssbb/Tool, domain/dfss, phase/improve]
---
# DFSS Design Scorecard

> A DFSS tracking tool that records each CTQ and its contributing parts and processes with its predicted capability (mean, σ, Z or DPMO), and rolls up to a predicted product-level quality (for example total DPU or RTY), updated as the design matures.

### Typical scorecards
| Scorecard | Content |
|---|---|
| **Performance** | Each CTQ: target, specification, predicted μ and σ (from transfer functions or Monte Carlo), Z / DPMO |
| **Parts** | Each critical part characteristic: supplier capability data |
| **Process** | Each assembly or process step: predicted DPU (from historical opportunity data) |
| **Software** | Defect density predictions |

**Roll-up:** total predicted DPU = Σ DPU, and predicted RTY ≈ e^(−DPU). It shows at each design review whether the design is on track for the target sigma level, and which elements drive the predicted defects.

<!-- ========================================================== RELIABILITY -->

## Relationships

- **is part of**: [[Concept Design Tools]]
- **uses**: [[Defects per Million Opportunities (DPMO)]], [[Monte Carlo Simulation]], [[Process Capability]]
- **is related to**: [[DMADV]], [[Design Review]]
- **is used in**: [[Improve Phase]]
