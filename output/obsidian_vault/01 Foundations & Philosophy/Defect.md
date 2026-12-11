---
id: defect
type: Concept
domain: "Foundations & Philosophy"
aliases: ["Nonconformity", "nonconformance", "error"]
tags: [lssbb/Concept, domain/foundations]
---
# Defect

> Any failure of a product or service to meet a customer requirement (a CTQ specification). A single unit can contain several defects.

### Definition
A **defect** (nonconformity) is a characteristic that does not meet its requirement: a dimension outside tolerance, a typo on an invoice, a missing item in an order, a call answered after 60 seconds when the CTQ is ≤ 60 s.

### Defects vs defectives
- Count **defects** when one unit can have several flaws (scratches on a car door, errors on a form). They are modelled with the [[Poisson Distribution|Poisson]] distribution and charted with [[c Chart (Count of Defects)|c]] or [[u Chart (Defects per Unit)|u]] charts.
- Count **[[Defective|defectives]]** when each unit is simply good or bad. They are modelled with the [[Binomial Distribution|binomial]] distribution and charted with [[p Chart (Proportion Defective)|p]] or [[np Chart (Number Defective)|np]] charts.

### Operational definition is everything
"Scratch" must be defined: how long, how deep, visible from what distance, under what light. Without an [[Operational Definition|operational definition]], two inspectors will count different defects, and the [[Attribute Agreement Analysis]] will fail.

### Defect metrics
[[Defects per Unit (DPU)|DPU]] = defects ÷ units · [[Defects per Opportunity (DPO)|DPO]] = defects ÷ (units × opportunities) · [[Defects per Million Opportunities (DPMO)|DPMO]] = DPO × 10⁶.

## Relationships

- **is part of**: [[Six Sigma & Lean Fundamentals]]
- **contrasts with**: [[Defective]]
- **is related to**: [[Critical to Quality (CTQ)]], [[Defects per Million Opportunities (DPMO)]], [[Defects per Unit (DPU)]], [[Opportunity (for a Defect)]], [[c Chart (Count of Defects)]], [[u Chart (Defects per Unit)]]
- **is measured by**: [[Defects per Unit (DPU)]]
- **is a prerequisite for**: [[Defects per Opportunity (DPO)]]
