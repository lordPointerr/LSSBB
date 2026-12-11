---
id: waste_analysis
type: Tool
domain: "Analyze Phase"
aliases: ["Waste identification", "muda analysis", "VA/NVA analysis"]
tags: [lssbb/Tool, domain/analyze, phase/measure, phase/analyze]
bok: "ASQ CSSBB VI.D.3"
---
# Waste Analysis

> Systematically identifying, classifying (using the eight wastes and value-added vs non-value-added) and quantifying the waste in a process (time, cost, space, inventory) to prioritize Lean improvements.

### How to do it
1. Map the process at activity level ([[Process Mapping]], [[Value Stream Map (VSM)]]).
2. For each step, classify it as **VA / BVA (necessary NVA) / NVA** ([[Value-Added vs Non-Value-Added Activities]]) and tag the type of waste (TIMWOODS, [[The Eight Wastes (TIMWOODS - DOWNTIME)]]).
3. Quantify time (touch time, wait time), distance ([[Spaghetti Diagram]]), inventory (units, days), labour cost, defects.
4. Summarize: % VA time ([[Process Cycle Efficiency (PCE)|PCE]]) and a Pareto of waste by type and by cost.
5. Generate countermeasures: eliminate, combine, rearrange, simplify (ECRS).

### Example summary (purchase requisition, per request; 8-hour working days)
| Category | Time | Share of ≈ 2,427 working minutes |
|---|---|---|
| Value-added (specify, approve budget once, order) | 45 min | 1.9% |
| Necessary NVA (compliance check) | 30 min | 1.2% |
| Waiting in approval queues (3 sequential approvals) | 3.8 days (1,824 min) | 75% |
| Rework (incomplete forms returned, 30% of requests) | 0.6 days avg (288 min) | 12% |
| Transport (paper forms between buildings) | 0.5 days (240 min) | 10% |

Dominant wastes: waiting and defects. Countermeasures: parallel e-approval with thresholds, and a mistake-proofed e-form.

<!-- ================================================== PATTERNS OF VARIATION -->

## Relationships

- **is part of**: [[Gap & Waste Analysis]]
- **uses**: [[Spaghetti Diagram]], [[The Eight Wastes (TIMWOODS - DOWNTIME)]], [[Time Study (Time Observation)]], [[Value Stream Map (VSM)]], [[Value-Added vs Non-Value-Added Activities]]
- **is related to**: [[Gap Analysis]], [[Process Cycle Efficiency (PCE)]], [[The Eight Wastes (TIMWOODS - DOWNTIME)]], [[Value-Added vs Non-Value-Added Activities]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
