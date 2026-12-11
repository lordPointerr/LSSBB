---
id: latin_square_design
type: Methodology
domain: "Improve Phase"
aliases: ["Latin square"]
tags: [lssbb/Methodology, domain/improve]
---
# Latin Square Design

> A design that controls two nuisance sources simultaneously (rows and columns, such as operators and days) with p treatments arranged in a p × p square, so that each treatment appears exactly once in each row and each column.

**Example (4 methods A–D, 4 operators × 4 days):**
| | Day 1 | Day 2 | Day 3 | Day 4 |
|---|---|---|---|---|
| Op 1 | A | B | C | D |
| Op 2 | B | C | D | A |
| Op 3 | C | D | A | B |
| Op 4 | D | A | B | C |

It needs only 16 runs to compare 4 methods while removing both operator and day effects. **Assumes no interactions** between treatments, rows and columns. Randomize the assignment of rows, columns and letters.

## Relationships

- **is part of**: [[Experimental Designs]]
- **extends / generalizes**: [[Randomized Complete Block Design (RCBD)]]
- **is related to**: [[Blocking]], [[Randomized Complete Block Design (RCBD)]]
