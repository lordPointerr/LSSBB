---
id: control_plan
type: Tool
domain: "Control Phase"
aliases: ["Control plan", "process control plan", "AIAG control plan"]
tags: [lssbb/Tool, domain/control, phase/control]
bok: "ASQ CSSBB VIII.C.2 · IASSC 5.3"
---
# Control Plan

> The document that specifies how a process will be kept in control after improvement. For each process step and critical characteristic (product or process) it lists the specification, measurement method, sample size and frequency, control method, reaction plan and owner. It is the main Control-phase deliverable.

### Typical columns (AIAG style, simplified)
| Process step | Characteristic (product / process) | Special class | Specification | Measurement method | Sample size & frequency | Control method | Reaction plan | Owner |
|---|---|---|---|---|---|---|---|---|
| 30 Turning | Shaft Ø 25.00 ± 0.05 (product) | CC | 24.95–25.05 | Air gauge (GR&R 8%) | 5 pcs/hour | X̄-R chart | OCAP-30; quarantine since last good subgroup | Operator / shift lead |
| 30 Turning | Spindle coolant temperature (process) | SC | 20 ± 2 °C | Thermocouple → PLC | Continuous | Alarm + interlock | Stop at alarm; maintenance call | PLC / maintenance |
| 40 Deburr | Burr present | – | None allowed | Fixture go/no-go | 100% | Poka-yoke fixture | Reject & rework; check tool | Operator |
| 60 Pack | Correct label | – | Matches order | Barcode scan | 100% | Scan-to-print interlock | Line stops on mismatch | Packer |

### Principles
- Every high-risk cause in the [[Process FMEA (PFMEA)|PFMEA]] needs a control in the control plan, and vice versa.
- Prefer controls at the top of the hierarchy (design out → poka-yoke → automated SPC → visual → inspection → training).
- Control the **Xs** (prevention), not just the Ys (detection).
- Include the measurement system and its MSA status, and a reaction plan for **every** row.
- AIAG distinguishes **prototype**, **pre-launch** and **production** control plans.

**Transactional example:** "Invoice field accuracy: 100% PO match check by the system (poka-yoke); weekly p chart of first-pass invoice accuracy; reaction: root-cause any week above the UCL; owner: AR supervisor."

## Relationships

- **is part of**: [[Control Plans & Other Controls]]
- **uses**: [[Poka-Yoke (Mistake-Proofing)]], [[Process FMEA (PFMEA)]], [[Response (Reaction) Plan]], [[Statistical Process Control (SPC)]]
- **is related to**: [[Benefits Validation & Tracking]], [[Layered Process Audits (LPA)]], [[Measurement System Re-Analysis]], [[Out-of-Control Action Plan (OCAP)]], [[Poka-Yoke (Mistake-Proofing)]], [[Process Documentation & Document Control]], [[Process Owner Handoff (Transition)]], [[Process Owner]], [[Response (Reaction) Plan]], [[Standard Work (Standardized Work)]], [[Statistical Process Control (SPC)]], [[Sustaining Improvements]], [[Training Plan]]
- **requires (prerequisite)**: [[Failure Mode and Effects Analysis (FMEA)]], [[Measurement System Analysis (MSA)]], [[Statistical Process Control (SPC)]]
- **is used in**: [[Control Phase]]
- **receives input from**: [[Failure Mode and Effects Analysis (FMEA)]], [[Process FMEA (PFMEA)]]
- **follows**: [[Implementation Plan]]
- **is illustrated by**: [[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]]
- **is used by**: [[Example Project 2- Reducing Invoice Errors (Transactional DMAIC)]], [[Example Project 3- Reducing Emergency Department Waiting (Healthcare Lean Six Sigma)]]
