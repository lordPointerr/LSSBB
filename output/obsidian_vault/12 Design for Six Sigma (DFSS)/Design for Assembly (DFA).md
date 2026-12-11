---
id: dfa
type: Tool
domain: "Design for Six Sigma (DFSS)"
aliases: ["DFA", "Boothroyd Dewhurst DFA", "assembly efficiency"]
tags: [lssbb/Tool, domain/dfss, phase/improve]
---
# Design for Assembly (DFA)

> Design guidelines and analysis (notably Boothroyd-Dewhurst DFA) aimed at reducing assembly time and errors: minimize the part count, eliminate separate fasteners, design parts for easy handling and insertion (symmetric or clearly asymmetric, self-locating), and build from the top down.

### Minimum part count test (for each part, ask)
1. Does the part move relative to the parts already assembled?
2. Must it be of a different material, or isolated, from the other parts?
3. Must it be separate to allow assembly or disassembly of other parts?

If all three answers are "no", the part is a candidate for **elimination or integration** into another part.

### DFA efficiency index (Boothroyd-Dewhurst)
```formula
E_DFA = (3 s × N_min) / t_total
```
3 s is an ideal assembly time per part.

**Example:** N_min = 4 theoretically necessary parts and a total assembly time of 120 s give E = 12/120 = **10%**. A redesign with snap fits and integrated features reaches 45 s, so E = 27%.

**Mistake-proofing link:** parts that can only fit one way ([[Poka-Yoke (Mistake-Proofing)]]) prevent assembly errors.

## Relationships

- **is part of**: [[Design for X (DFX)]]
- **is a type of**: [[Design for X (DFX) (dfx)]]
- **was developed / popularized by**: [[Geoffrey Boothroyd & Peter Dewhurst]]
- **is related to**: [[Design for Manufacturability (DFM)]], [[Design for Manufacture and Assembly (DFMA)]], [[Poka-Yoke (Mistake-Proofing)]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Design for Manufacture and Assembly (DFMA)]]
