---
id: standard_work_combination_sheet
type: Tool
domain: "Lean Enterprise & Lean Tools"
aliases: ["Standard work combination table", "SWCT", "work combination chart"]
tags: [lssbb/Tool, domain/lean_enterprise, phase/improve]
---
# Standard Work Combination Sheet

> A standard work document that charts, for each work element of an operator's cycle, the manual time, automatic machine time and walking time on a timeline against takt time, revealing waiting, overlap opportunities and whether the cycle fits takt.

**Example (operator running 2 machines, takt = 60 s)**
| # | Element | Manual (s) | Auto (s) | Walk (s) |
|---|---|---|---|---|
| 1 | Unload/load lathe & start | 12 | 40 | – |
| 2 | Walk to mill | – | – | 4 |
| 3 | Unload/load mill & start | 10 | 35 | – |
| 4 | Deburr & inspect part | 15 | – | – |
| 5 | Walk back to lathe | – | – | 4 |
| **Total operator work** | | **37** | | **8** → **45 s of work** |

**Reading the timeline:** the lathe is started at second 12 and runs automatically for 40 s, so it finishes at second 52. The operator is back at the lathe at second 45 (12 + 4 + 10 + 15 + 4) and **waits 7 s**, so the real cycle is **52 s**. That fits the 60 s takt. Meanwhile the mill (started at second 26, 35 s automatic) finishes at second 61, before the operator returns to it at about second 68, so the operator never waits for the mill. The combination sheet makes this hidden waiting visible. Options: shorten the lathe's automatic cycle, or move a useful manual task (such as part of the deburring) into the 7-second window. Either brings the cycle down to 45 s and frees capacity.

## Relationships

- **is part of**: [[Workplace Organization & Standard Work]]
- **is a type of**: [[Standard Work (Standardized Work)]]
- **is related to**: [[Line Balancing]], [[Takt Time]], [[Time Study (Time Observation)]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Standard Work (Standardized Work)]]
