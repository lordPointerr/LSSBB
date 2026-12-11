---
id: raci_matrix
type: Tool
domain: "Team Management"
aliases: ["RACI", "RASCI", "responsibility assignment matrix", "RAM"]
tags: [lssbb/Tool, domain/team_management, phase/define, phase/control]
---
# RACI Matrix

> A responsibility assignment chart that lists tasks or decisions against people and marks who is Responsible (does it), Accountable (owns it; exactly one), Consulted (two-way input) and Informed (one-way updates).

| Task | Black Belt | Process owner | Sponsor | IT | Operators |
|---|---|---|---|---|---|
| Collect baseline data | A | C | I | R | R |
| Run Gage R&R | A/R | C | – | – | R |
| Approve solution | R | C | **A** | C | C |
| Update SOPs | C | **A** | I | – | R |
| Monitor control chart after handoff | I | **A** | I | – | R |

**Rules:** exactly one **A** per row; at least one **R**; avoid too many **C**s, which slow decisions. Variants add **S** (support) or use **DACI** (driver, approver, contributor, informed).

## Relationships

- **is part of**: [[Team Formation & Roles]]
- **is related to**: [[Matrix Diagram]], [[Process Owner Handoff (Transition)]], [[Project Charter]], [[Team Roles in an Improvement Project]]
- **is used in**: [[Control Phase]], [[Define Phase]]
- **is used by**: [[Implementation Plan]]
