---
id: control_vs_spec_limits
type: Concept
domain: "Control Phase"
aliases: ["Control limits versus specification limits", "voice of process vs voice of customer"]
tags: [lssbb/Concept, domain/control]
---
# Control Limits vs Specification Limits

> Control limits come from the process (what it does) and judge stability. Specification limits come from the customer (what is required) and judge conformance. Mixing them up causes wrong decisions; comparing them is the job of capability analysis.

| | Control limits | Specification limits |
|---|---|---|
| Source | Process data (calculated) | Customer / engineering (decided) |
| Voice | Voice of the process | Voice of the customer |
| Question answered | Is the process **stable** (predictable)? | Is the product **acceptable**? |
| Applies to | The plotted statistic (averages, ranges, individuals, p…) | Individual units |
| When they change | When the process changes | When the requirements change |

**Classic error:** drawing the specification limits on an X̄ chart. Averages vary less than individuals (σ/√n), so a stable process can have **averages** comfortably within the specifications while many **individual** parts are out of specification.

### Four possible states (after Wheeler)
| | Conforming (capable) | Producing nonconforming |
|---|---|---|
| **In control** | Ideal state | Threshold state: needs a system change (DMAIC) |
| **Out of control** | Brink of chaos: conforming for now, by luck | State of chaos: fix the special causes first |

## Relationships

- **is part of**: [[SPC Fundamentals]]
- **is related to**: [[Control Limits]], [[Pre-Control]], [[Process Capability]], [[Process Stability (Statistical Control)]], [[Specification Limits (USL, LSL, Target)]], [[Voice of the Process (VOP)]]
