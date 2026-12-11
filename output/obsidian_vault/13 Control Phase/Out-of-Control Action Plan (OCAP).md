---
id: ocap
type: Tool
domain: "Control Phase"
aliases: ["OCAP", "out of control action plan", "reaction plan for SPC"]
tags: [lssbb/Tool, domain/control, phase/control]
bok: "ASQ CSSBB VIII.A"
---
# Out-of-Control Action Plan (OCAP)

> A predefined, step-by-step flowchart of the actions to take when a control chart signals: verify the signal and the measurement, contain the affected product, investigate likely causes using a checklist, correct, document and escalate. Responses are fast and consistent and do not depend on individual judgment.

### Example: OCAP for a coating-thickness X̄-R chart
1. **Signal:** a point beyond the limits, or a run-rule violation.
2. **Verify:** re-measure the subgroup. Gage check OK? Data entry correct? If it was a false alarm, record it and continue.
3. **Contain:** quarantine the product made since the last in-control subgroup and notify the shift lead.
4. **Investigate,** following the checklist built from the FMEA and past signals, most likely first:
   - (a) pump pressure within 2.0–2.4 bar?
   - (b) viscosity of the new lot within specification?
   - (c) nozzle clogged? (visual check)
   - (d) line speed setpoint changed?
5. **Correct** the cause found. Re-sample 3 subgroups to confirm the return to control.
6. **Disposition** the quarantined product: measure 100% or release.
7. **Document** it in the chart log (cause, action, person).
8. **Escalate** to the process engineer if no cause is found within 30 minutes, or if the signal repeats within 24 hours.

A good OCAP grows over time: each newly discovered cause is added to the checklist, which builds process knowledge.

## Relationships

- **is part of**: [[SPC Fundamentals]]
- **is a type of**: [[Response (Reaction) Plan]]
- **is related to**: [[Control Plan]], [[Response (Reaction) Plan]], [[Special Cause Variation]], [[Western Electric Rules]]
- **is used in**: [[Control Phase]]
- **is used by**: [[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]], [[Statistical Process Control (SPC)]]
- **is illustrated by**: [[Space Shuttle Columbia and Normalization of Deviance (2003)]]
