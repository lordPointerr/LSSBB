---
id: cause_effect_diagram
type: Tool
domain: "Analyze Phase"
aliases: ["Fishbone diagram", "Ishikawa diagram", "C&E diagram", "6M diagram", "herringbone"]
tags: [lssbb/Tool, domain/analyze, phase/analyze, phase/measure]
bok: "IASSC 2.1 · ASQ CSSBB VI.D.2"
---
# Cause-and-Effect (Fishbone / Ishikawa) Diagram

> A diagram that organizes possible causes of a problem (the effect, at the fish's head) into major categories such as the 6Ms (Man, Machine, Method, Material, Measurement, Mother Nature), branching into sub-causes. It is one of the seven basic quality tools.

### Category sets
| Context | Categories |
|---|---|
| Manufacturing (6M) | Man/People, Machine, Method, Material, Measurement, Mother Nature (Environment). Sometimes Management or Money is added |
| Service (4P) | Policies, Procedures, People, Plant/Equipment |
| Service (4S) | Surroundings, Suppliers, Systems, Skills |
| Marketing (8P) | Product, Price, Place, Promotion, People, Process, Physical evidence, Productivity |

### Steps
1. Write the effect (a specific, measurable problem) in the head.
2. Draw the main bones with the categories.
3. Brainstorm causes under each category. For each cause, ask "why does this happen?" to add sub-branches.
4. Review for completeness; mark the causes that data could test.
5. Prioritize the likely causes ([[Multivoting]], [[Cause-and-Effect Matrix (XY Matrix)]]) and plan verification.

### Example (text form): effect = "Solder bridges on PCB assembly"
```text
Machine:     stencil worn; reflow profile drift; squeegee pressure varies
Method:      paste print speed set too high; no stencil cleaning frequency
Material:    paste viscosity varies by lot; pad design spacing tight (design)
Man:         new operators on night shift; inconsistent manual touch-up
Measurement: SPI inspection threshold too lax; AOI false-call fatigue
Environment: humidity changes paste slump; temperature in print area
```
**Remember:** a fishbone lists *hypotheses*, not facts. Its value is completeness and team alignment. Verification comes next. The tool was developed and popularized by Kaoru Ishikawa in Japanese industry (first used in the 1940s and widely spread from the 1960s).

## Relationships

- **is part of**: [[Root Cause Analysis]]
- **was developed / popularized by**: [[Kaoru Ishikawa]]
- **is a type of**: [[Seven Basic Quality Tools]]
- **uses**: [[Brainstorming]]
- **feeds into**: [[Cause-and-Effect Matrix (XY Matrix)]], [[Root Cause Verification]]
- **is related to**: [[5 Whys]], [[Affinity Diagram]], [[Brainstorming]], [[Cause-and-Effect Matrix (XY Matrix)]], [[Interrelationship Digraph]], [[Ishikawa's Company-Wide Quality Control]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
- **is used by**: [[8D Problem Solving]], [[Root Cause Analysis (RCA)]]
- **is a prerequisite for**: [[Failure Mode and Effects Analysis (FMEA)]]
