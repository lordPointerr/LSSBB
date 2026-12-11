---
id: poka_yoke
type: Tool
domain: "Lean Enterprise & Lean Tools"
aliases: ["Mistake-proofing", "error-proofing", "poka yoke", "baka-yoke", "fail-safe"]
tags: [lssbb/Tool, domain/lean_enterprise, phase/improve, phase/control]
bok: "ASQ CSSBB VIII.B · IASSC 5.1"
---
# Poka-Yoke (Mistake-Proofing)

> Devices or methods that prevent errors from occurring, or make them immediately obvious so they cannot become defects. They are classified as contact, fixed-value (counting) and motion-step (sequence) methods, with control (prevent or stop) or warning functions. The concept was developed by Shigeo Shingo.

### Methods
| Method | Principle | Examples |
|---|---|---|
| **Contact** | Physical shape, size, position or colour reveals or prevents errors | Asymmetric connectors that fit only one way; locating pins; part-present sensors |
| **Fixed-value (counting)** | A known number of items or actions must be completed | Kit trays with one pocket per part; a torque tool that counts bolts |
| **Motion-step (sequence)** | Steps must be done in the correct order | The next step is enabled only after the previous one is confirmed; checklists in software flows |

### Functions
- **Control (prevention) type:** stops the process or physically prevents the error (strongest).
- **Warning type:** alerts with lights or buzzers (weaker, because people can ignore it).

### Real-world examples
- **Fuel nozzles:** in many countries, unleaded petrol nozzles are smaller than diesel or leaded ones, so they fit only the matching filler necks.
- **Medical gas connectors:** pin-index and diameter-index safety systems prevent connecting the wrong gas to a patient.
- **ATMs that return the card before dispensing cash,** so the card is not forgotten.
- **Cars that will not start unless in Park** (or with the clutch pressed); microwave ovens that stop when the door opens.
- **Spell-checkers and form validation** in software (warning type).

### Shingo's insight
Errors (human mistakes) are inevitable. Defects are not. Separate the two: detect the error and correct it before it becomes a defect ([[Zero Quality Control (ZQC)]]).

## Relationships

- **is part of**: [[Built-in Quality (Jidoka & Mistake-Proofing)]]
- **was developed / popularized by**: [[Shigeo Shingo]]
- **reduces / eliminates**: [[Waste of Defects]]
- **is related to**: [[Control Plan]], [[Design for Assembly (DFA)]], [[Detection (D)]], [[Jidoka (Autonomation)]], [[Noise Strategies (Counter-Measures to Noise)]], [[Process FMEA (PFMEA)]], [[Risk Analysis & Mitigation (Solutions)]], [[Solution Generation]], [[Source Inspection]], [[Waste of Defects]], [[Zero Quality Control (ZQC)]]
- **is used in**: [[Control Phase]], [[Improve Phase]]
- **is used by**: [[Control Plan]], [[Jidoka (Autonomation)]], [[Sustaining Improvements]], [[Zero Quality Control (ZQC)]]
- **is illustrated by**: [[Example Project 2- Reducing Invoice Errors (Transactional DMAIC)]], [[Formula 1 Pit Stops and Hospital Handovers]], [[Mumbai's Dabbawalas]], [[Therac-25 Radiation Overdoses (1985–1987)]], [[WHO Surgical Safety Checklist (2008–2009)]]
