---
id: blocking
type: Concept
domain: "Improve Phase"
aliases: ["Blocks", "block design", "nuisance factor"]
tags: [lssbb/Concept, domain/improve]
bok: "ASQ CSSBB VII.A.2"
---
# Blocking

> Arranging experimental runs into groups (blocks) of homogeneous conditions, such as days, raw-material batches or machines, so that block-to-block nuisance variation is removed from the error, making factor effects more precise.

**Example:** a 2³ experiment needs 8 runs, but only 4 can be done per day. Running 4 runs on day 1 and 4 on day 2, with the **block (day) confounded with the ABC interaction** (usually negligible), means a day-to-day shift does not bias any main effect or two-factor interaction.

The [[Paired t-Test|paired t-test]] is the simplest form of blocking: each pair is a block.

## Relationships

- **is part of**: [[DOE Fundamentals & Planning]]
- **was developed / popularized by**: [[Sir Ronald A. Fisher]]
- **is related to**: [[Confounding & Aliasing]], [[Latin Square Design]], [[Paired t-Test]], [[Randomization]], [[Randomized Complete Block Design (RCBD)]]
- **is used by**: [[Design of Experiments (DOE)]], [[Randomized Complete Block Design (RCBD)]]
- **is a prerequisite for**: [[Design of Experiments (DOE)]]
