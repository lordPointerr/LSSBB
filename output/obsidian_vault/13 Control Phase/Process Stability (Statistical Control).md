---
id: process_stability
type: Concept
domain: "Control Phase"
aliases: ["In statistical control", "stable process", "predictability", "in control"]
tags: [lssbb/Concept, domain/control]
bok: "IASSC 2.4"
---
# Process Stability (Statistical Control)

> A process is stable, or in statistical control, when only common-cause variation is present, so its output is predictable within limits over time. Stability is shown by a control chart with no out-of-control signals and is a prerequisite for capability analysis and valid prediction.

**Stable ≠ good.** A stable process can be consistently bad: stable but not capable, the "threshold state". Stability means predictable.

**Why stability first?**
- Capability indices predict future performance only if the process will behave tomorrow as it did today.
- Hypothesis tests comparing "before vs after" assume each period is internally stable.
- The improvements of a project can be demonstrated convincingly only against a stable baseline.

**How to judge it:** at least 20–25 subgroups plotted on an appropriate chart, with no rule violations ([[Western Electric Rules]]), and process knowledge that no changes occurred during the period.

## Relationships

- **is part of**: [[SPC Fundamentals]]
- **uses**: [[Control Chart]]
- **is related to**: [[Common Cause Variation]], [[Control Limits vs Specification Limits]], [[Process Capability]], [[Special Cause Variation]], [[Statistical Process Control (SPC)]]
- **requires (prerequisite)**: [[Control Chart]]
- **is detected by**: [[Special Cause Variation]]
- **is a prerequisite for**: [[Process Capability]]
