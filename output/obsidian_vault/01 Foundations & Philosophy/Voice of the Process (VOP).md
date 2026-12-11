---
id: voice_of_process
type: Concept
domain: "Foundations & Philosophy"
aliases: ["VOP", "natural process limits", "process voice"]
tags: [lssbb/Concept, domain/foundations]
---
# Voice of the Process (VOP)

> What the process actually delivers, expressed by its natural variation (control limits, typically mean ± 3σ). Capability analysis compares it with the voice of the customer (specification limits).

- **Voice of the process:** control limits / natural tolerance (μ ± 3σ) computed **from data**.
- **Voice of the customer:** [[Specification Limits (USL, LSL, Target)|specification limits]] set **by the customer** (LSL, USL, target).
- **[[Process Capability|Capability]]** = VOC ÷ VOP. For example, [[Cp (Process Capability Ratio)|Cp]] = (USL − LSL) ÷ 6σ.

A process can be:

- **stable but not capable** (it predictably makes defects): needs a system change;
- **capable but unstable** (it makes good parts until it doesn't): needs SPC and special-cause control;
- **both** (the goal), or **neither** (stabilize first).

!!! warning "Never mix the two voices"
    Do not draw specification limits on a control chart of averages, and do not use control limits as specifications. See [[Control Limits vs Specification Limits]].

## Relationships

- **is part of**: [[Variation & Process Thinking]]
- **contrasts with**: [[Voice of the Customer (VOC)]]
- **is related to**: [[Control Limits vs Specification Limits]], [[Control Limits]], [[Process Capability]], [[Specification Limits (USL, LSL, Target)]], [[Voice of the Business (VOB)]]
