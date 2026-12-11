---
id: response_plan
type: Tool
domain: "Control Phase"
aliases: ["Reaction plan", "response plan", "escalation plan"]
tags: [lssbb/Tool, domain/control, phase/control]
bok: "IASSC 5.3"
---
# Response (Reaction) Plan

> The documented actions to take when a monitored characteristic signals out of control or out of specification: who acts, how to contain affected output, how to diagnose and correct, when to escalate, and how to record it. It is part of the control plan.

### Elements
1. **Trigger:** the specific signal (control-chart rule, specification violation, alarm, KPI threshold).
2. **Immediate response:** stop or continue? Contain (quarantine, hold shipments, notify the customer if needed).
3. **Diagnosis:** a checklist of likely causes ([[Out-of-Control Action Plan (OCAP)|OCAP]]).
4. **Correction and verification:** confirm the return to control.
5. **Escalation:** who is notified, and when (time-based and severity-based).
6. **Documentation:** the log, and feedback into the FMEA and control plan.

**Example (service KPI):** if the call-abandon rate exceeds the UCL on the daily p chart, the team lead checks staffing against the forecast within 1 hour, activates on-call agents if understaffed, and logs the cause. Two signals in a week escalate to the operations manager for a root-cause review.

## Relationships

- **is part of**: [[Control Plans & Other Controls]]
- **is related to**: [[Control Plan]], [[Out-of-Control Action Plan (OCAP)]]
- **is used in**: [[Control Phase]]
- **has subtype**: [[Out-of-Control Action Plan (OCAP)]]
- **is used by**: [[Control Plan]]
