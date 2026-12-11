---
id: p_diagram
type: Tool
domain: "Design for Six Sigma (DFSS)"
aliases: ["Parameter diagram", "P diagram"]
tags: [lssbb/Tool, domain/dfss, phase/analyze, phase/improve]
---
# P-Diagram (Parameter Diagram)

> A block diagram of a system's ideal function showing the input signal, the intended output (response), the control factors (designer's choices), the noise factors (uncontrollable variation) and the error states (unintended outputs or failure modes). It is used in robust design and DFMEA.

### Example: automotive brake system
| Element | Content |
|---|---|
| **Signal** | Pedal force |
| **Ideal response** | Vehicle deceleration proportional to pedal force |
| **Control factors** | Pad material, rotor diameter and thickness, caliper piston area, cooling vents |
| **Noise factors** | Temperature (fade), water and humidity, pad and rotor wear, load, road salt corrosion, manufacturing variation in friction coefficient |
| **Error states** | Fade, judder, squeal, pull to one side, excessive pedal travel |

The error states become **failure modes** and the noise factors become **causes** in the [[Design FMEA (DFMEA)|DFMEA]]. The control factors are candidates for a robust-design DOE.

## Relationships

- **is part of**: [[Robust Design & Taguchi Methods]]
- **uses**: [[Noise Factors]]
- **feeds into**: [[Design FMEA (DFMEA)]]
- **is related to**: [[DCOV]], [[Design FMEA (DFMEA)]], [[Functional Requirements (FRs)]], [[Noise Factors]], [[Robust Design]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is used by**: [[Robust Design]]
