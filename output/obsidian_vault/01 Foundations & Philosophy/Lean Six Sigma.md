---
id: lean_six_sigma
type: Methodology
domain: "Foundations & Philosophy"
aliases: ["LSS", "Lean 6 Sigma"]
tags: [lssbb/Methodology, domain/foundations]
bok: "ASQ CSSBB I.A.2 · IASSC 1.4"
---
# Lean Six Sigma

> An integrated improvement approach that combines Lean's focus on speed, flow and waste elimination with Six Sigma's focus on variation reduction, statistical rigour and project discipline, usually within the DMAIC framework.

### The integration logic
- Six Sigma alone can make a process **capable** without making it **fast**: a highly capable process can still hold weeks of WIP.
- Lean alone can make a process **fast** without making it **capable**: flow breaks down when variation and defects are high.
- **Variation and waste feed each other.** Variable arrival and process times create queues ([[Little's Law|Little's Law]], queueing theory), and defects create rework loops (the [[Hidden Factory]]). Fixing both together is more powerful than fixing either alone.

[[Michael L. George|Michael L. George]]'s book *Lean Six Sigma: Combining Six Sigma Quality with Lean Speed* (2002) popularized the combined approach.

### How it looks in practice
| DMAIC phase | Lean contribution | Six Sigma contribution |
|---|---|---|
| Define | Value and customer definition, value stream scope | Charter, VOC→CTQ, SIPOC |
| Measure | VSM, lead time, WIP, PCE, takt | Data plan, MSA, capability, DPMO |
| Analyze | Waste analysis, constraint/bottleneck, VA/NVA | Hypothesis tests, regression, root cause verification |
| Improve | Flow, pull, SMED, 5S, standard work, kaizen events | DOE, optimization, pilots with statistical verification |
| Control | Visual management, poka-yoke, leader standard work | SPC, control plans, response plans |

### Project types under an LSS deployment
- **Just-do-it:** quick fixes when the cause and the solution are known.
- **[[Kaizen Event (Rapid Improvement Event)|Kaizen events]]:** 3–5 days, waste and flow in a defined area.
- **[[DMAIC|DMAIC]] projects:** 3–6 months, complex problems with unknown causes.
- **[[Design for Six Sigma (DFSS)|DFSS]]:** new designs.

See [[Choosing an Improvement Approach]].

## Relationships

- **is part of**: [[Six Sigma & Lean Fundamentals]]
- **extends / generalizes**: [[Lean]], [[Six Sigma]]
- **was developed / popularized by**: [[Michael L. George]]
- **is related to**: [[2002 · Lean Six Sigma (Michael George)]], [[DMAIC]], [[Lean Enterprise & Lean Tools]], [[Lean vs Six Sigma]], [[Lean]], [[Six Sigma]]
- **contrasts with**: [[Lean vs Six Sigma]]
- **is illustrated by**: [[AlliedSignal - Honeywell Six Sigma]]
