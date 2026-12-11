---
id: sipoc
type: Tool
domain: "Define Phase"
aliases: ["SIPOC diagram", "COPIS", "high-level process map"]
tags: [lssbb/Tool, domain/define, phase/define, phase/measure]
bok: "ASQ CSSBB V.A · IASSC 2.1"
---
# SIPOC

> A high-level process map listing Suppliers, Inputs, the Process in 4–7 major steps, Outputs and Customers (often with requirements). It is used in Define to agree process boundaries, identify customers and inputs, and frame the project.

### How to build it (recommended order)
1. **P**rocess: name it, define the start and end points, list 4–7 high-level steps (verb + noun).
2. **O**utputs: what the process produces.
3. **C**ustomers: who receives each output, and their key requirements.
4. **I**nputs: what the process needs.
5. **S**uppliers: who provides each input, and requirements for them.

### Example: hospital outpatient blood test
| Suppliers | Inputs | Process | Outputs | Customers |
|---|---|---|---|---|
| Physician | Test order (electronic) | 1. Receive order | Test result report | Ordering physician (result ≤ 2 h, accurate) |
| Patient | Patient identity, sample | 2. Register & identify patient | Billing record | Patient (short wait, one needle stick) |
| Supplier | Tubes, labels, reagents | 3. Draw & label sample | Stored sample | Insurer (correct coding) |
| IT | LIS system | 4. Transport to lab | | |
| Lab staff | Analyzer, QC material | 5. Analyze & validate | | |
| | | 6. Report result | | |

### Tips
- Keep it high level. The detail comes later in [[Process Mapping]] and [[Value Stream Map (VSM)|VSM]].
- The SIPOC often reveals unknown customers, unclear start and end points, or inputs with no defined requirements, all of which are common sources of defects.
- **COPIS** is the same tool built from the customer backwards, which emphasizes customer focus.

## Relationships

- **is part of**: [[Business Case, Charter & Scope]]
- **produces**: [[Project Scope]]
- **is related to**: [[Business Systems & Processes]], [[Customer (Internal & External)]], [[Customer Identification]], [[Process Hierarchy (Levels)]], [[Process Mapping]], [[Process]], [[Project Charter]], [[Stakeholders & Stakeholder Impact]], [[Value Stream Map (VSM)]]
- **is used in**: [[Define Phase]], [[Measure Phase]]
- **is used by**: [[Customer Identification]], [[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]], [[Project Scope]]
