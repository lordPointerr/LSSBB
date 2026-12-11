<!-- domain: case_studies -->
# End-to-End Example Projects (illustrative, with computed data)

::: node project_cnc_shaft_variation
name: Example Project 1: Reducing Shaft Diameter Variation (Manufacturing DMAIC)
type: Example Project
summary: An illustrative Black Belt DMAIC project on a CNC turning cell producing shafts (Ø 25.00 ± 0.05 mm) with roughly 1–2% oversize scrap. MSA, capability, multi-vari, regression and a 2³ DOE show coolant temperature and tool-wear compensation as the critical Xs; the improved process reaches Cpk above 2 and is held with X̄-R charts and a control plan.
part_of: topic_example_projects
illustrates: dmaic, gage_rr, cpk, ppk, multi_vari_analysis, simple_linear_regression, full_factorial_design, xbar_r_chart, control_plan
uses: project_charter, sipoc, measurement_system_analysis, within_vs_overall_sigma, design_of_experiments, ocap, benefits_validation
:::
*Illustrative project: the company and data are invented for teaching. The data are generated and analyzed by code, so the numbers are internally consistent.*

### Define
- **Problem statement:** over the last 6 months, about **1.3% of shafts** from CNC cell 4 have been scrapped at final inspection, almost all of them **oversize** (diameter > 25.050 mm), costing about $6,000 a month and causing two late customer deliveries.
- **Goal:** reduce the out-of-specification rate to < 0.1% (Ppk ≥ 1.33) within 4 months, without increasing cycle time.
- **Scope:** cell 4, shaft family S-25; out of scope: heat treatment and the other cells (candidates for replication).
- **SIPOC** start and end: bar stock received at the cell → shaft packed. **CTQ:** diameter 25.000 ± 0.050 mm.
- **Team:** BB (lead), process engineer, two operators (one per shift), maintenance technician, quality technician. Sponsor: plant manager. Finance partner agreed the scrap-cost baseline.

### Measure
1. **MSA:** the first [[gage_rr|GR&R]] on the bench micrometer gave %Study Var ≈ 35%, which was unacceptable. Root cause: an inconsistent measuring position on a slightly tapered shaft. After a fixture and a documented method (a measuring point marked at 20 mm from the shoulder), the GR&R improved to ≈ 12% and ndc ≥ 5, which is acceptable for the study.
2. **Baseline:** 25 subgroups of 5 consecutive shafts over 5 days, on all shifts. The process is roughly normal and the X̄ chart shows drifts between subgroups.
3. **Capability:** **Cpk ≈ 0.9** but **Ppk ≈ 0.7**. The gap between within and overall σ ([[within_vs_overall_sigma]]) shows that a large share of the variation is **between subgroups** (drift over time), and the mean sits above nominal.

### Analyze
- A **multi-vari study** (positional: 3 points along the shaft; cyclical: consecutive parts; temporal: hourly) showed the **temporal** family dominating: diameters grow during the first two hours after start-up and after each tool change.
- **Hypotheses:** thermal growth of the spindle and part (coolant temperature) and insert wear, with infrequent offset compensation.
- **Regression** of the diameter on the coolant temperature (logged by the machine) showed a significant slope (larger diameter at higher coolant temperature), explaining a large share of the drift.
- An **FMEA** update ranked "coolant temperature uncontrolled" and "manual, infrequent wear offset" highest.

### Improve
- A **2³ full factorial** (factors: coolant chiller on/off, wear-offset interval 25 vs 100 parts, insert grade A vs B), with 2 replicates, found strong effects for the **chiller** and the **offset interval**, a small interaction between them, and no significant insert-grade effect.
- **Solution:** a coolant chiller holding 20 ± 1 °C, automatic in-process gauging with wear compensation every 25 parts, a warm-up cycle at start-up, and the nominal setpoint re-centred.
- **Pilot:** 2 weeks. Re-measured capability **Cpk > 2** and **Ppk > 2** (see the computed summary), with no scrap.

### Control
- An [[xbar_r_chart|X̄-R chart]] on the diameter (5 parts per hour) and an [[imr_chart|I-MR]] chart on the coolant temperature, with an [[ocap|OCAP]] for each.
- A [[control_plan|control plan]] covering the chiller set-point alarm (interlock), the gauging and compensation verification at each shift start, and quarterly GR&R.
- Updated standard work and training; handoff to the cell's process owner.
- **Benefits:** scrap fell from ≈ 1.3% to ≈ 0. Finance validated savings of about **$70k a year** (scrap, rework and expediting), plus on-time delivery restored.
- **Replication:** cells 2 and 5 run the same shaft families (yokoten plan).

{{example:project_shaft_summary}}

::: node project_invoice_cycle_time
name: Example Project 2: Reducing Invoice Errors (Transactional DMAIC)
type: Example Project
summary: An illustrative DMAIC project in accounts receivable. An invoice error rate of about 6% drives disputes and slow payment. A Pareto, stratification and χ² tests show that most errors come from emailed PDF orders with incomplete purchase-order data. Mistake-proofed order entry and EDI onboarding cut errors to about 1.3%, which is verified with a two-proportion test and held with a p chart.
part_of: topic_example_projects
illustrates: dmaic, pareto_chart, stratification, chi_square_test_of_independence, two_proportion_test, poka_yoke, p_chart, lean_service
uses: project_charter, voice_of_customer, operational_definition, data_collection_plan, attribute_agreement_analysis, control_plan, benefits_validation
:::
*Illustrative project with computed data.*

### Define
- **VOC:** customer complaints and payment disputes, and interviews with 8 key accounts: "invoices don't match our PO".
- **CTQ:** an invoice is defective if any of 6 fields (customer, PO number, item, quantity, price, tax code) does not match the customer's PO ([[operational_definition]]).
- **Problem statement:** about 6% of invoices are defective (about 300 per month), causing about $27k a month in rework and credits and 9 extra days of DSO.
- **Goal:** ≤ 1.5% defective invoices in 5 months, without increasing the processing cost per invoice.

### Measure
- An [[attribute_agreement_analysis|attribute agreement study]] of the two auditors on 50 invoices (including borderline cases) raised kappa from 0.68 to 0.92 after clarifying the field definitions.
- **Data collection plan:** a random sample of 50 invoices a day for 4 weeks, stratified by order channel, customer, clerk, product type and PO completeness.
- **Baseline:** about 6% defective (5.8% in the audit sample). A p chart showed the process stable (common cause), so a system change is needed.

### Analyze
- **Pareto of error types:** wrong price (≈ 40%) and missing or wrong PO number (≈ 28%) were the vital few, about two-thirds of all errors.
- **Stratification + χ² tests:** the error rate differs strongly by **order channel** (emailed PDF orders much worse than EDI or the portal), while the differences by **clerk** are not significant. That was evidence against blaming individuals.
- **PO completeness:** invoices whose incoming PO lacked a contract price reference had a several-fold higher error rate (verified with a two-proportion test).
- **Root causes:** manual re-keying of prices from emailed PDFs; no price lookup against the contract; the PO number was not a mandatory field.

### Improve
- A **mistake-proofed order-entry form** ([[poka_yoke]]): mandatory PO field, automatic contract-price lookup with a flag on any mismatch, quantity checked against the customer's unit of measure.
- **EDI onboarding** for the 20 largest customers using email orders.
- A **pilot** with two clerks for 2 weeks: about 1.3% defective, **significantly lower** than the baseline in a [[two_proportion_test|two-proportion test]] (see the computed summary).

### Control
- A weekly [[p_chart|p chart]] of first-pass invoice accuracy, with a [[response_plan]] (root-cause review on any signal).
- System controls (mandatory fields, price-lookup interlock) are the main controls, with audits as backup.
- Handoff to the AR manager. Finance validated savings of about **$20k a month** and a **6-day DSO reduction** (cash).

{{example:project_invoice_summary}}

::: node project_ed_wait_time
name: Example Project 3: Reducing Emergency Department Waiting (Healthcare Lean Six Sigma)
type: Example Project
summary: An illustrative hospital Lean Six Sigma project. Door-to-provider time (median about 50 minutes) is analyzed with Little's Law, value stream mapping and arrival-versus-staffing analysis. A fast-track stream for low-acuity patients and staffing aligned to demand, tested first in a discrete-event simulation and then a pilot, cut the median wait to under 30 minutes.
part_of: topic_example_projects
illustrates: lean_healthcare, littles_law, value_stream_map, discrete_event_simulation, mann_whitney_test, run_chart, heijunka
uses: project_charter, voice_of_customer, process_cycle_efficiency, pilot_study, control_plan, imr_chart
:::
*Illustrative project with simulated data.*

### Define
- **Y:** door-to-provider time (minutes from arrival registration to first provider contact). **Baseline:** median ≈ 50 min, 90th percentile about 2 hours. **Goal:** median ≤ 30 min and 90th percentile ≤ 60 min in 6 months.
- **VOC:** patient complaints about waiting; clinicians' concern about the safety of patients waiting for hours; left-without-being-seen (LWBS) rates.
- **Stakeholders:** ED physicians and nurses, registration, the bed-management team, hospital leadership. A strong [[stakeholder_analysis]] was essential (clinician autonomy).

### Measure
- A **value stream map** of arrival → triage → registration → waiting room → treatment space → provider → disposition. PCE was well under 10%, and most of the time was spent waiting.
- **[[littles_law|Little's Law]] check:** a daytime arrival rate of about 9 patients per hour and an average wait of about 1 hour imply about 9 patients waiting on average, consistent with head counts in the waiting room (see the computed summary).
- **Arrival pattern by hour vs staffing:** peaks from 10:00 to 14:00 and from 17:00 to 21:00, while provider staffing was flat.

### Analyze
- **Stratification by acuity** (Emergency Severity Index): low-acuity patients (ESI 4–5, about 40% of arrivals) waited longest, queued behind sicker patients for the same treatment spaces. A [[mann_whitney_test|Mann-Whitney test]] confirmed the difference.
- Waiting time increases sharply when the arrivals in the preceding hour exceed provider capacity, which is the queueing effect of utilization approaching 100%.
- **Root causes:** a single queue for all acuities; a staffing pattern not aligned with demand (mura); serial triage and registration.

### Improve
- **Split flow / fast track:** low-acuity patients are seen in a dedicated area by a nurse practitioner during the peaks (a separate value stream).
- Provider-in-triage at peak hours, bedside registration (parallel instead of serial work), and staffing shifted toward the peaks (a form of [[heijunka|capacity leveling]] to match demand).
- A **[[discrete_event_simulation|discrete-event simulation]]** of the scenarios predicted the largest gain from fast track plus peak staffing, before any change was made on the floor.
- **Pilot:** 4 weeks. The median door-to-provider time fell to under 30 minutes, a statistically significant change (see the computed summary). The LWBS rate fell, and quality indicators for high-acuity patients were monitored as consequential metrics and did not worsen.

### Control
- A daily [[run_chart|run chart]] and I-MR chart of the median door-to-provider time, reviewed in the ED's daily huddle (tiered management).
- A **control plan:** fast-track opening criteria (census triggers), a staffing template, an escalation protocol when the waiting census exceeds a threshold ([[response_plan]]).
- Standard work for the triage nurse and the fast-track provider; visual board of waiting patients by acuity.
- **Results sustained** at 6 months; replication planned in a second hospital's ED.

{{example:project_ed_summary}}
