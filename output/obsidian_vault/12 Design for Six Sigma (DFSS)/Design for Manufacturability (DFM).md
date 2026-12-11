---
id: dfm
type: Tool
domain: "Design for Six Sigma (DFSS)"
aliases: ["DFM", "design for manufacturing", "producibility"]
tags: [lssbb/Tool, domain/dfss, phase/improve]
---
# Design for Manufacturability (DFM)

> Designing parts so they can be produced easily, consistently and economically with available processes: robust tolerances matched to process capability, standard materials and features, process-appropriate geometry, and fewer operations and setups.

### Guidelines
- Specify tolerances **no tighter than function requires**, and check them against the process Cpk.
- Use **standard materials, sizes, holes and fasteners**. Avoid special tooling.
- Follow **process-specific rules:** uniform wall thickness and draft angles (molding), minimum bend radii (sheet metal), avoiding deep narrow pockets (machining), designing for one-direction machining (fewer setups).
- Minimize the number of operations and setups, and make datums clear for fixturing.
- Involve manufacturing engineers and suppliers early.

**Example:** changing a hole tolerance from ±0.01 mm to ±0.05 mm (function allows it) lets a drilled hole replace a reamed one, saving an operation, with Cpk going from 0.8 to 2.1.

## Relationships

- **is part of**: [[Design for X (DFX)]]
- **is a type of**: [[Design for X (DFX) (dfx)]]
- **is related to**: [[Design for Assembly (DFA)]], [[Process Capability]], [[Tolerance Design (tolerance_design)]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Design for Manufacture and Assembly (DFMA)]]
