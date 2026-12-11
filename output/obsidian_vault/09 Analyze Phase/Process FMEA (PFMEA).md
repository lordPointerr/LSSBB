---
id: pfmea
type: Tool
domain: "Analyze Phase"
aliases: ["PFMEA", "process FMEA"]
tags: [lssbb/Tool, domain/analyze, phase/measure, phase/analyze, phase/improve, phase/control]
---
# Process FMEA (PFMEA)

> An FMEA of a manufacturing, assembly or service process that analyzes how each process step could fail to meet its requirements, the effects on downstream operations and customers, the causes (the 6Ms), and the process controls that prevent or detect them.

- **Input:** the process flow diagram, the special characteristics from the DFMEA, historical defects, the [[Cause-and-Effect Matrix (XY Matrix)|C&E matrix]].
- **Effects** are considered at three levels: the plant (scrap, rework), the next customer (assembly problems) and the end user.
- **Assumption:** the design is correct (it is analyzed in the [[Design FMEA (DFMEA)|DFMEA]]).
- **Output:** a prioritized list of process improvements (often [[Poka-Yoke (Mistake-Proofing)|mistake-proofing]]) and the content of the [[Control Plan|control plan]]. Every high-risk cause needs a control in the control plan.
- **Service example:** a hospital medication-administration PFMEA (steps: prescribe → transcribe → dispense → administer → monitor) is a classic healthcare application.

## Relationships

- **is part of**: [[Failure Mode & Effects Analysis]]
- **is a type of**: [[Failure Mode and Effects Analysis (FMEA)]]
- **feeds into**: [[Control Plan]]
- **is related to**: [[Design FMEA (DFMEA)]], [[Failure Mode and Effects Analysis (FMEA)]], [[Poka-Yoke (Mistake-Proofing)]], [[Process Mapping]]
- **is used in**: [[Analyze Phase]], [[Control Phase]], [[Improve Phase]], [[Measure Phase]]
- **is used by**: [[Control Plan]]
