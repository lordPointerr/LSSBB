---
id: pre_control
type: Tool
domain: "Control Phase"
aliases: ["Pre-control", "stoplight control", "rainbow chart", "PC"]
tags: [lssbb/Tool, domain/control, phase/control]
---
# Pre-Control

> A simple shop-floor technique based on specification limits. The tolerance is divided into green (the middle half), yellow (the outer quarters) and red (outside the specifications) zones, and decision rules on pairs of consecutive parts tell the operator when to run, adjust or stop. It is suitable only for capable processes.

### Rules (classic version)
1. **Setup qualification:** run until **5 consecutive parts are green**.
2. **Running:** periodically sample **2 consecutive parts**:
   - both green, or one green and one yellow → continue;
   - two yellows on the same side → adjust (the process has shifted);
   - two yellows on opposite sides → stop and investigate (the variation increased);
   - any red → stop, adjust, re-qualify.
3. **Frequency:** aim for about 6 sample pairs between typical adjustments.

**History:** developed in the 1950s by consultants at Rath & Strong; Dorian Shainin promoted it.

**Pros:** simple, no calculations, immediate decisions, small samples.
**Cons:** based on specifications, not process behaviour; gives no information about stability or about special causes inside the green zone; inappropriate for processes with low capability (Cpk < about 1.1). Statisticians debate it. Use it for capable processes with simple setup-drift behaviour.

<!-- ========================================================= CONTROL PLANS -->

## Relationships

- **is part of**: [[Advanced & Special-Purpose Control Charts]]
- **is an alternative to**: [[X̄-R Chart (Average and Range Chart)]]
- **was developed / popularized by**: [[Dorian Shainin]]
- **is related to**: [[Control Limits vs Specification Limits]], [[Specification Limits (USL, LSL, Target)]]
- **is used in**: [[Control Phase]]
