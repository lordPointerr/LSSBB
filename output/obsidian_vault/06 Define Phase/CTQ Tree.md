---
id: ctq_tree
type: Tool
domain: "Define Phase"
aliases: ["CTQ tree", "critical to quality tree", "need-driver-CTQ tree"]
tags: [lssbb/Tool, domain/define, phase/define]
---
# CTQ Tree

> A tree diagram that breaks a broad customer need into specific drivers and then into measurable CTQs with specifications, translating vague VOC into project-ready metrics.

### Structure
**Need** (general, from the customer's language) → **Drivers** (more specific aspects) → **CTQs** (measurable, with targets and specifications).

### Example: online pharmacy
```text
Need: "Get my medication quickly and correctly"
├── Driver: Speed
│   ├── CTQ: Order-to-dispatch time ≤ 4 h (95% of orders)
│   └── CTQ: Dispatch-to-delivery ≤ 24 h (USL 48 h)
├── Driver: Accuracy
│   ├── CTQ: Wrong drug/strength = 0 (target), DPMO tracked
│   └── CTQ: Correct quantity (100% scan verification)
└── Driver: Information
    ├── CTQ: Status notification ≤ 1 h after each step
    └── CTQ: Pharmacist callback ≤ 2 h on query
```
Build it from left to right with customers or VOC data, check that the CTQs fully cover the need, then choose the project Y among the CTQs with the biggest gaps.

## Relationships

- **is part of**: [[Voice of the Customer]]
- **is a type of**: [[Tree Diagram]]
- **uses**: [[Voice of the Customer (VOC)]]
- **produces**: [[Critical to Quality (CTQ)]]
- **requires (prerequisite)**: [[Critical to Quality (CTQ)]], [[Voice of the Customer (VOC)]]
- **is used in**: [[Define Phase]]
- **is related to**: [[Critical to Quality (CTQ)]], [[Project Scope]], [[Tree Diagram]], [[Y = f(X) (Transfer Function)]]
- **receives input from**: [[Voice of the Customer (VOC)]]
