---
id: opportunity
type: Concept
domain: "Foundations & Philosophy"
aliases: ["Defect opportunity", "opportunities for error"]
tags: [lssbb/Concept, domain/foundations]
---
# Opportunity (for a Defect)

> A measurable chance for a defect to occur in a unit, that is, a CTQ characteristic that can fail. Counting opportunities lets processes of different complexity be compared with DPMO.

### Why opportunities?
A printed circuit board with 1,000 solder joints is much more complex than a washer. Dividing defects by opportunities normalizes for complexity, so you can compare an assembly, an invoice and a surgery on one scale ([[Defects per Million Opportunities (DPMO)|DPMO]], [[Sigma Level (Process Sigma)|sigma level]]).

### Rules for counting opportunities
1. Count only characteristics that are **critical to the customer** ([[Critical to Quality (CTQ)|CTQ]]) and that can actually fail.
2. An opportunity must be **measurable and inspectable**.
3. Count each opportunity type once per unit. Do not count the same failure twice.
4. **Fix the definition and keep it fixed.** Changing the opportunity count changes the DPMO.

### Gaming risk
Inflating opportunities (counting every keystroke on a form as an opportunity) makes DPMO look small and the sigma level look high. Many practitioners therefore prefer DPU or % defective for internal tracking, and use DPMO only for cross-process benchmarking.

### Example
An invoice has 6 CTQ fields (customer, address, PO number, item, quantity, price). One field per invoice is one opportunity, so there are 6 opportunities per invoice. 1,000 invoices with 45 field errors gives DPO = 45 ÷ 6,000 = 0.0075 and DPMO = 7,500 (about a 3.9σ process).

## Relationships

- **is part of**: [[Six Sigma & Lean Fundamentals]]
- **is related to**: [[Critical to Quality (CTQ)]], [[Defect]], [[Defects per Million Opportunities (DPMO)]], [[Defects per Opportunity (DPO)]]
- **is used by**: [[Defects per Million Opportunities (DPMO)]], [[Defects per Opportunity (DPO)]]
- **is a prerequisite for**: [[Defects per Opportunity (DPO)]]
