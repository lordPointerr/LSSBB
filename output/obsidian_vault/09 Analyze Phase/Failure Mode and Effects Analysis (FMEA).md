---
id: fmea
type: Tool
domain: "Analyze Phase"
aliases: ["FMEA", "failure mode and effects analysis", "failure modes and effects analysis"]
tags: [lssbb/Tool, domain/analyze, phase/measure, phase/analyze, phase/improve, phase/control]
bok: "ASQ CSSBB VI.C · IASSC 2.1"
---
# Failure Mode and Effects Analysis (FMEA)

> A structured, team-based, bottom-up risk analysis that, for each function or process step, identifies potential failure modes, their effects and causes, rates Severity, Occurrence and Detection, and prioritizes actions (by RPN or Action Priority) to reduce risk before failures reach the customer.

### Types
[[Design FMEA (DFMEA)|Design FMEA]] · [[Process FMEA (PFMEA)|Process FMEA]] · FMEA-MSR (monitoring and system response, for diagnostics in vehicles) · system/concept FMEA · service and software FMEAs.

### Worksheet columns (classic form)
Item or process step → function / requirement → **failure mode** (how it fails) → **effect** (consequence for the customer) → **S** → **cause** (why it fails) → prevention controls → **O** → detection controls → **D** → **RPN / AP** → recommended actions → owner and date → actions taken → new S/O/D.

### Example (PFMEA, wheel assembly, illustrative ratings)
| Step / function | Failure mode | Effect | S | Cause | Prevention | O | Detection | D | RPN |
|---|---|---|---|---|---|---|---|---|---|
| Torque 5 wheel nuts to 140 Nm | Nut under-torqued | Wheel can loosen → loss of control | 10 | Wrong program selected on nutrunner | Program auto-selected from VIN scan | 3 | Nutrunner torque/angle monitoring, line stop on NOK | 2 | 60 |
| | Nut missing | Same | 10 | Operator skips a nut | Socket tray light guide | 4 | Nutrunner counts 5 OK cycles before release | 2 | 80 |
| | Cross-threaded nut | Stud damage, loosening | 10 | Nut started at an angle | Nut-runner with soft start | 4 | Final visual check | 8 | 320 |

The third row has the highest RPN, and weak detection given severity 10, so it is the priority. Actions: add angle monitoring to detect cross-threading (D → 3) and a guided nut start (O → 2).

### Rules
- **Severity first:** a severity of 9–10 needs attention whatever its RPN.
- Reduce **occurrence** by changing the design or process (prevention), and **detection** by better controls. Severity changes only with design changes.
- An FMEA is a **living document**: update it after changes, field failures and projects. It is the basis of the [[Control Plan]].
- History: FMEA originated in US military procedures in the late 1940s (MIL-P-1629), was used in the 1960s aerospace programmes, and was adopted in the automotive industry in the 1970s.

## Relationships

- **is part of**: [[Failure Mode & Effects Analysis]]
- **uses**: [[Action Priority (AP)]], [[Detection (D)]], [[Occurrence (O)]], [[Risk Priority Number (RPN)]], [[Severity (S)]]
- **feeds into**: [[Control Plan]]
- **is related to**: [[AIAG-VDA FMEA Handbook]], [[AIAG-VDA Seven-Step FMEA Approach]], [[Boeing 737 MAX and MCAS (2018–2019)]], [[Cause-and-Effect Matrix (XY Matrix)]], [[Design FMEA (DFMEA)]], [[Fault Tree Analysis (FTA)]], [[Process Decision Program Chart (PDPC)]], [[Process FMEA (PFMEA)]], [[Project Risk Management]]
- **requires (prerequisite)**: [[Cause-and-Effect (Fishbone - Ishikawa) Diagram]], [[Process Mapping]]
- **is used in**: [[Analyze Phase]], [[Control Phase]], [[Improve Phase]], [[Measure Phase]]
- **receives input from**: [[Cause-and-Effect Matrix (XY Matrix)]]
- **has subtype**: [[Action Priority (AP)]], [[Design FMEA (DFMEA)]], [[Detection (D)]], [[Occurrence (O)]], [[Process FMEA (PFMEA)]], [[Risk Priority Number (RPN)]], [[Severity (S)]]
- **is extended by**: [[FMECA (Failure Mode, Effects & Criticality Analysis)]]
- **is used by**: [[Risk Analysis & Mitigation (Solutions)]]
- **is a prerequisite for**: [[Control Plan]]
- **is illustrated by**: [[Boeing 737 MAX and MCAS (2018–2019)]], [[Mars Climate Orbiter- Lost to Units (1999)]], [[Space Shuttle Challenger- O-Rings, Cold and Data (1986)]], [[Space Shuttle Columbia and Normalization of Deviance (2003)]], [[Therac-25 Radiation Overdoses (1985–1987)]]
