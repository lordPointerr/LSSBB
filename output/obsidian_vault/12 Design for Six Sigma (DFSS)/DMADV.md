---
id: dmadv
type: Methodology
domain: "Design for Six Sigma (DFSS)"
aliases: ["DMADV", "Define-Measure-Analyze-Design-Verify"]
tags: [lssbb/Methodology, domain/dfss]
bok: "ASQ CSSBB IX.A"
---
# DMADV

> The most common DFSS roadmap: Define the design goals, Measure the customer needs and CTQs, Analyze and select a design concept, Design the details and optimize them, and Verify the design's performance with pilots before full launch.

| Phase | Purpose | Typical deliverables and tools |
|---|---|---|
| **Define** | Project goals, scope, business case, design charter | Charter, multi-generation plan, risk assessment |
| **Measure** | Identify customers, capture VOC, translate it to CTQs with targets | VOC, [[Kano Model|Kano]], [[Quality Function Deployment (QFD) - House of Quality|QFD]] HOQ 1, [[Benchmarking (benchmarking)]], CTQ scorecard |
| **Analyze** | Generate and evaluate concepts, select the best; high-level design | [[Functional Requirements (FRs)|Functional analysis]], [[TRIZ (Theory of Inventive Problem Solving)|TRIZ]], [[Pugh Concept Selection Matrix|Pugh]], [[Design FMEA (DFMEA)|DFMEA]], capability predictions |
| **Design** | Detailed design; optimize parameters and tolerances; plan the process | [[Design of Experiments (DOE)|DOE]]/[[Response Surface Methodology (RSM)|RSM]], [[Robust Design]], [[Tolerance Design (tolerance_design)]], [[Monte Carlo Simulation|Monte Carlo]], [[Design for X (DFX) (dfx)|DFX]], [[DFSS Design Scorecard]] |
| **Verify** | Pilot, validate against the CTQs, hand over to production / operations | [[Pilot Study|Pilot]], capability study, [[Control Plan]], [[Design Review|design reviews]] |

**Example (service design):** designing a new online mortgage pre-approval process. CTQs: decision within 10 minutes, 99.5% data accuracy, an effortless experience (CES ≤ 2). Concepts are compared with Pugh, the chosen design is simulated ([[Discrete-Event Simulation]]), then piloted with 200 applicants and verified against the CTQs before national rollout.

## Relationships

- **is part of**: [[DFSS Roadmaps]]
- **is a type of**: [[Design for Six Sigma (DFSS)]]
- **uses**: [[Design of Experiments (DOE)]], [[Kano Model]], [[Pilot Study]], [[Pugh Concept Selection Matrix]], [[Quality Function Deployment (QFD) - House of Quality]], [[TRIZ (Theory of Inventive Problem Solving)]], [[Tolerance Design (tolerance_design)]]
- **contrasts with**: [[DMAIC]]
- **is related to**: [[DFSS Design Scorecard]], [[DFSS vs DMAIC]], [[DMEDI]], [[IDOV]], [[Quality Function Deployment (QFD) - House of Quality]]
- **is extended by**: [[DMADOV]]
