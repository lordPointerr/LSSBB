---
id: project_invoice_cycle_time
type: Example Project
domain: "Real-World Case Studies"
tags: [lssbb/ExampleProject, domain/case_studies]
---
# Example Project 2: Reducing Invoice Errors (Transactional DMAIC)

> An illustrative DMAIC project in accounts receivable. An invoice error rate of about 6% drives disputes and slow payment. A Pareto, stratification and χ² tests show that most errors come from emailed PDF orders with incomplete purchase-order data. Mistake-proofed order entry and EDI onboarding cut errors to about 1.3%, which is verified with a two-proportion test and held with a p chart.

*Illustrative project with computed data.*

### Define
- **VOC:** customer complaints and payment disputes, and interviews with 8 key accounts: "invoices don't match our PO".
- **CTQ:** an invoice is defective if any of 6 fields (customer, PO number, item, quantity, price, tax code) does not match the customer's PO ([[Operational Definition]]).
- **Problem statement:** about 6% of invoices are defective (about 300 per month), causing about $27k a month in rework and credits and 9 extra days of DSO.
- **Goal:** ≤ 1.5% defective invoices in 5 months, without increasing the processing cost per invoice.

### Measure
- An [[Attribute Agreement Analysis|attribute agreement study]] of the two auditors on 50 invoices (including borderline cases) raised kappa from 0.68 to 0.92 after clarifying the field definitions.
- **Data collection plan:** a random sample of 50 invoices a day for 4 weeks, stratified by order channel, customer, clerk, product type and PO completeness.
- **Baseline:** about 6% defective (5.8% in the audit sample). A p chart showed the process stable (common cause), so a system change is needed.

### Analyze
- **Pareto of error types:** wrong price (≈ 40%) and missing or wrong PO number (≈ 28%) were the vital few, about two-thirds of all errors.
- **Stratification + χ² tests:** the error rate differs strongly by **order channel** (emailed PDF orders much worse than EDI or the portal), while the differences by **clerk** are not significant. That was evidence against blaming individuals.
- **PO completeness:** invoices whose incoming PO lacked a contract price reference had a several-fold higher error rate (verified with a two-proportion test).
- **Root causes:** manual re-keying of prices from emailed PDFs; no price lookup against the contract; the PO number was not a mandatory field.

### Improve
- A **mistake-proofed order-entry form** ([[Poka-Yoke (Mistake-Proofing)]]): mandatory PO field, automatic contract-price lookup with a flag on any mismatch, quantity checked against the customer's unit of measure.
- **EDI onboarding** for the 20 largest customers using email orders.
- A **pilot** with two clerks for 2 weeks: about 1.3% defective, **significantly lower** than the baseline in a [[Two-Proportion Test|two-proportion test]] (see the computed summary).

### Control
- A weekly [[p Chart (Proportion Defective)|p chart]] of first-pass invoice accuracy, with a [[Response (Reaction) Plan]] (root-cause review on any signal).
- System controls (mandatory fields, price-lookup interlock) are the main controls, with audits as backup.
- Handoff to the AR manager. Finance validated savings of about **$20k a month** and a **6-day DSO reduction** (cash).


> [!example] Computed worked example: Project 2 data: Pareto, stratified χ² tests and before/after p chart

> **Baseline audit (Measure):** 1,000 randomly sampled invoices, 58 defective = **5.8%** (simulated).
>
> | Error type | Count | % of errors | Cumulative % |
> | :--- | ---: | ---: | ---: |
> | Wrong price | 23 | 40% | 40% |
> | Missing/wrong PO | 16 | 28% | 67% |
> | Wrong quantity | 10 | 17% | 84% |
> | Address | 5 | 9% | 93% |
> | Tax code | 4 | 7% | 100% |
>
> | Stratifier | Error rate by group | χ² test of independence |
> | :--- | :--- | :--- |
> | Order channel | Email/PDF 10.2% · Portal 4.0% · EDI 1.8% | χ² = 26.2, df = 2, **p < 0.0001** |
> | Clerk | Clerk 1 7.8% · Clerk 2 5.5% · Clerk 3 4.3% · Clerk 4 5.6% | χ² = 2.7, df = 3, p = 0.4402 |
>
> **Channel matters, the clerk does not.** Errors come from the **process** (re-keying emailed PDF orders), not from individual people.
>
> **Pilot (Improve):** mistake-proofed order entry, 1,600 invoices, 21 defective = **1.31%**. Two-proportion z = 6.49, p < 0.0001. The reduction is significant and large (5.8% → 1.3%).
>
> ![[project_invoice_summary_59.svg]]
> *Right: limits recomputed for the new phase after the mistake-proofed form went live (week 9).*


## Relationships

- **is part of**: [[End-to-End Example Projects]]
- **illustrates**: [[Chi-Square Test of Independence]], [[DMAIC]], [[Lean in Services & Office (Lean Office)]], [[Pareto Chart]], [[Poka-Yoke (Mistake-Proofing)]], [[Stratification]], [[Two-Proportion Test]], [[p Chart (Proportion Defective)]]
- **uses**: [[Attribute Agreement Analysis]], [[Benefits Validation & Tracking]], [[Control Plan]], [[Data Collection Plan]], [[Operational Definition]], [[Project Charter]], [[Voice of the Customer (VOC)]]
