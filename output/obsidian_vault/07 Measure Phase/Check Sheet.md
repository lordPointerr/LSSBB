---
id: check_sheet
type: Tool
domain: "Measure Phase"
aliases: ["Tally sheet", "check sheet", "defect concentration diagram", "checklist"]
tags: [lssbb/Tool, domain/measure, phase/measure]
---
# Check Sheet

> A simple structured form for collecting data in real time at the place where it is generated: tally sheets for frequencies, defect-location (concentration) diagrams, checklists and stratified data sheets. It is one of the seven basic quality tools.

### Types
- **Tally (frequency) check sheet:** marks per category per time period.
- **Defect location / concentration diagram:** a drawing of the product on which defects are marked where they occur, revealing spatial patterns (for example scratches always near a fixture clamp).
- **Measurement (distribution) check sheet:** tallies in measurement bins, which build a histogram as you collect.
- **Checklist:** confirms that required steps were done.

### Example: tally of invoice errors
| Error type | Mon | Tue | Wed | Thu | Fri | Total |
|---|---|---|---|---|---|---|
| Wrong price | ||||| | |||| | ||||| || | |||| | ||||| | 25 |
| Missing PO | ||| | || | |||| | ||| | || | 14 |
| Wrong quantity | || | | | ||| | || | | | 9 |
| Tax code | | | | | || | | | 4 |

Include stratification columns (who, where, when) so the data can be sliced later.

## Relationships

- **is part of**: [[Data Types & Data Collection]]
- **is a type of**: [[Seven Basic Quality Tools]]
- **feeds into**: [[Histogram]], [[Pareto Chart]]
- **is related to**: [[Data Collection Plan]], [[Histogram]], [[Stratification]]
- **is used in**: [[Measure Phase]]
- **is used by**: [[Data Collection Plan]], [[Pareto Chart]]
