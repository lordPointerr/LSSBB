<!-- domain: business_measures -->
# Organizational Process Management & Measures

::: node stakeholders
name: Stakeholders & Stakeholder Impact
type: Concept
summary: Individuals or groups who affect or are affected by a process or project, such as customers, employees, managers, shareholders, suppliers, regulators and the community. Assessing a change's impact on each group is part of responsible improvement.
aliases: Stakeholder, impact on stakeholders
part_of: topic_stakeholders
related: stakeholder_analysis, customer, sipoc
bok: ASQ CSSBB II.A
:::
### Typical stakeholder groups
| Group | Typical interests | Possible impact of a process change |
|---|---|---|
| External customers | Quality, price, delivery, service | Better CTQs, but possibly transition disruption |
| Employees / operators | Workload, job security, skills, safety | New standard work, training, roles |
| Managers | Budgets, KPIs, control | Reallocated resources, new metrics |
| Shareholders / owners | Profit, growth, risk | Savings, capacity, risk reduction |
| Suppliers | Volume, specifications, payment terms | New requirements, fewer suppliers |
| Regulators | Compliance, safety | Revalidation, notifications |
| Community | Environment, employment | Waste, emissions, jobs |

### Assessing the impact
For each group, ask what changes for them, how they will perceive it, and which risks and benefits it brings. Plan mitigation (training, communication, phased transition), then feed the results into the [[stakeholder_analysis]] and [[communication_plan]].

::: node stakeholder_power_interest_grid
name: Power–Interest Grid
type: Tool
summary: A 2×2 grid that classifies stakeholders by their power (influence) over the project and their interest in it, to decide how to engage them: manage closely, keep satisfied, keep informed, or monitor.
aliases: Power interest grid, influence-interest matrix, stakeholder map
part_of: topic_stakeholders
related: stakeholder_analysis
phase: Define
:::
| | **Low interest** | **High interest** |
|---|---|---|
| **High power** | *Keep satisfied* (e.g. CFO, IT director) | *Manage closely* (e.g. sponsor, plant manager, process owner) |
| **Low power** | *Monitor* (e.g. other departments) | *Keep informed* (e.g. operators, end users) |

Watch for people in "keep satisfied" who might move to high interest and oppose the project. Engage them early.

::: node benchmarking
name: Benchmarking
type: Tool
summary: Systematically comparing an organization's processes and performance with internal units, competitors or best-in-class organizations in any industry, to set realistic stretch targets and to adapt superior practices.
aliases: Best practice benchmarking, competitive benchmarking, functional benchmarking
part_of: topic_benchmarking
phase: Define, Improve
related: gap_analysis, case_xerox_benchmarking, project_identification
bok: ASQ CSSBB II.B
:::
### Types of benchmarking
| Type | Compare with | Pros / cons |
|---|---|---|
| **Internal** | Other sites, lines, teams in the same organization | Easy data access; limited breakthrough ideas |
| **Competitive** | Direct competitors | Most relevant metrics; data hard to get, legal limits |
| **Functional / industry** | Same function in non-competing companies | Cooperation easier; good ideas |
| **Generic / best-in-class** | Any organization excelling at the process | Breakthrough ideas; must adapt to context |
| **Performance** vs **process** | Metrics only vs how the work is done | Process benchmarking reveals the "how" behind the numbers |

### Process (adapted from Xerox / Robert Camp)
1. Decide what to benchmark: a critical process and its metrics.
2. Identify benchmarking partners.
3. Collect data: your own baseline first, then the partner's (visits, surveys, public data).
4. Determine the performance gap and project future performance.
5. Communicate the findings and gain acceptance.
6. Set functional goals.
7. Develop action plans.
8. Implement and monitor.
9. Recalibrate benchmarks.

### Real example
Xerox benchmarked **L.L. Bean**, a mail-order outdoor clothing company, for warehouse order picking in the early 1980s. A non-competitor in another industry turned out to be the best model for Xerox's spare-parts distribution. See [[case_xerox_benchmarking]].

### Pitfalls and ethics
- Copying practices without understanding the context (Toyota's tools without its management system).
- Comparing metrics that are defined differently. Agree [[operational_definition|operational definitions]] first.
- Follow a benchmarking code of conduct: legality, confidentiality, reciprocity (share what you ask for), and no sharing of competitive pricing.

::: node kpi
name: Key Performance Indicator (KPI)
type: Metric
summary: A small set of quantifiable measures, tied to strategic objectives, that show how well an organization, process or team is performing. Each KPI has a clear operational definition, a target and an owner.
aliases: KPI, key performance indicator, metric
part_of: topic_performance_measures
related: leading_lagging_indicators, balanced_scorecard, operational_definition, project_metrics
bok: ASQ CSSBB II.C.1
phase: Define, Control
:::
### Characteristics of a good KPI
- **Aligned:** linked to a strategic objective or CTQ.
- **Operationally defined:** formula, data source, frequency, inclusion and exclusion rules ([[operational_definition]]).
- **Actionable and owned:** someone can influence it and is accountable for it.
- **Few:** a "vital few" at each level, typically 5–10.
- **Balanced:** financial and non-financial, leading and lagging, efficiency and effectiveness, so that improving one does not damage another.
- **Displayed over time:** shown as a run or control chart, not as a single number versus target.

### KPI tree (example)
Return on capital → operating margin → cost per unit → (scrap rate, OEE, labour hours per unit) → process Xs (setup time, first-pass yield...).

!!! warning "Red/green dashboards and tampering"
    Judging a KPI by comparing this month with last month or with target invites [[tampering]]. Plot it on a control chart and react only to signals, or to a stable but unacceptable average, which calls for a project.

::: node leading_lagging_indicators
name: Leading vs Lagging Indicators
type: Concept
summary: Lagging indicators measure outcomes after the fact (profit, complaints, defects shipped). Leading indicators measure drivers that predict those outcomes (first-pass yield, preventive maintenance compliance, training completion, process capability).
aliases: Leading indicators, lagging indicators, predictive metrics
part_of: topic_performance_measures
related: kpi, balanced_scorecard, y_equals_f_x
:::
| Lagging (outcome) | Leading (driver) |
|---|---|
| Warranty cost | In-process Cpk, final audit defect rate |
| Customer churn | Customer effort score, first-contact resolution |
| Lost-time injuries | Near-miss reports, safety observations completed |
| On-time delivery | Schedule attainment, WIP level, changeover time |
| Revenue | Pipeline value, quote conversion rate |

**Link to Y = f(X):** lagging indicators are usually Big Ys. Leading indicators are often the critical Xs or little ys. Good scorecards pair each lagging KPI with one or two leading ones so problems are caught early.

::: node balanced_scorecard
name: Balanced Scorecard
type: Tool
summary: A strategic performance framework by Kaplan and Norton (1992) that balances financial measures with customer, internal business process, and learning and growth measures, linked in a cause-and-effect strategy map.
aliases: BSC, balanced score card, strategy map
part_of: topic_performance_measures
developed_by: person_kaplan_norton
related: kpi, leading_lagging_indicators, hoshin_kanri, strategic_planning
bok: ASQ CSSBB II.C.1
phase: Control
:::
| Perspective | Key question | Example measures |
|---|---|---|
| **Financial** | How do we look to shareholders? | Revenue growth, operating margin, ROCE, COPQ |
| **Customer** | How do customers see us? | NPS, retention, on-time delivery, complaints |
| **Internal business process** | What must we excel at? | Cycle time, first-pass yield, Cpk, OEE |
| **Learning and growth** | Can we keep improving and creating value? | Training hours, belts certified, employee engagement, ideas implemented |

**Strategy map:** a cause-and-effect chain from learning and growth → internal processes → customer → financial. For example, trained belts → shorter lead time and fewer defects → higher on-time delivery and NPS → revenue growth and margin. Lean Six Sigma projects usually move internal-process measures to drive the customer and financial results.

::: node customer_loyalty_metrics
name: Customer Loyalty & Satisfaction Metrics
type: Metric
summary: Measures of customer attitudes and behaviour: satisfaction (CSAT), effort (CES), advocacy (NPS), retention and churn, repeat purchase, share of wallet and customer lifetime value (CLV).
aliases: CSAT, CES, retention rate, churn rate, CLV, customer lifetime value
part_of: topic_performance_measures
related: net_promoter_score, voice_of_customer, kano_model
bok: ASQ CSSBB II.C.1
phase: Define, Control
:::
| Metric | Definition / formula |
|---|---|
| CSAT | % of respondents rating 4–5 on a 5-point satisfaction scale |
| CES (customer effort score) | Average rating of "How easy was it to…" |
| [[net_promoter_score|NPS]] | % promoters − % detractors |
| Retention rate | Customers at end of period (excluding new ones) ÷ customers at start |
| Churn rate | 1 − retention rate |
| Share of wallet | Your sales to a customer ÷ their total category spend |
| CLV (simple) | m · r ÷ (1 + d − r), with margin m per period, retention r and discount rate d |

**CLV example:** margin $200/year, retention 80%, discount rate 10%: CLV = 200 × 0.8 ÷ (1 + 0.10 − 0.80) = **$533**. Raising retention to 90% gives CLV = 180 ÷ 0.20 = **$900**. Small retention gains are worth a lot, which is why reducing defects that drive churn pays.

**Satisfaction is not loyalty:** "satisfied" customers still defect. Behavioural measures (retention, repeat purchase) are more reliable than attitudes.

::: node net_promoter_score
name: Net Promoter Score (NPS)
type: Metric
summary: A loyalty metric based on the question "How likely are you to recommend us?" (0–10). NPS = % promoters (9–10) − % detractors (0–6), ranging from −100 to +100.
aliases: NPS, net promoter
part_of: topic_performance_measures
is_a: customer_loyalty_metrics
related: voice_of_customer, survey_design
phase: Define, Control
:::
```formula
NPS = %Promoters (9–10) − %Detractors (0–6)        Passives (7–8) count only in the denominator
```
Introduced by Fred Reichheld (HBR, 2003, "The One Number You Need to Grow").

### Worked example with margin of error
1,000 responses: 520 promoters, 300 passives, 180 detractors.

- NPS = 52% − 18% = **+34**.
- Treat each response as +1 / 0 / −1. The variance per response is p_P + p_D − (p_P − p_D)² = 0.52 + 0.18 − 0.34² = 0.5844.
- SE = √(0.5844 / 1000) = 0.0242, so the 95% CI is 34 ± 1.96 × 2.42 ≈ **34 ± 4.7 points**.
- A month-to-month move from 34 to 37 on this sample size is **not** a significant change.

### Black Belt use
- Use detractor comments as a [[voice_of_customer|VOC]] source and categorize them with an [[affinity_diagram]] and [[pareto_chart]].
- Drill down from NPS to operational CTQs (delivery time, first-contact resolution) that can be improved.
- Criticisms: a single question, high sampling error, cultural differences in scale use, and gaming if it is tied to bonuses.

::: node performance_dashboard
name: Performance Dashboard
type: Tool
summary: A visual display of the vital few KPIs for a process, team or organization, designed so problems and trends are visible at a glance. Ideally it shows metrics over time with control limits, not just red/green status.
aliases: Dashboard, scorecard display, KPI board
part_of: topic_performance_measures
related: kpi, visual_management, control_chart
phase: Control
:::
### Design principles
- Few metrics, each with an owner, a target and an [[operational_definition|operational definition]].
- Show **trends** (run or control charts) rather than isolated numbers. A single red cell invites overreaction ([[tampering]]).
- Tier the dashboards: executive (monthly, strategic) → department (weekly) → team board (daily, visual, hand-updated).
- Include leading and lagging indicators ([[leading_lagging_indicators]]).
- Link each red metric to an action: a countermeasure, a project or an escalation.
- Keep design clean (see [[visual_management]]): consistent scales, no decorative 3-D, labelled axes, and colour reserved for status with a text label.

<!-- ------------------------------------------------------- financial -->
::: node time_value_of_money
name: Time Value of Money
type: Concept
summary: The principle that money today is worth more than the same amount in the future because it can be invested. Future cash flows are discounted to present value with PV = FV ÷ (1 + r)ⁿ.
aliases: TVM, discounting, present value, future value
part_of: topic_financial_measures
precedes: npv
:::
```formula
FV = PV × (1 + r)ⁿ           PV = FV ÷ (1 + r)ⁿ
Annuity (equal payment C for n periods):  PV = C × [1 − (1 + r)⁻ⁿ] ÷ r
```
- **r** is the discount rate: the company's cost of capital (WACC) or a hurdle rate set by Finance.
- **Example:** $10,000 of savings received in 3 years at r = 8% is worth 10,000 ÷ 1.08³ = **$7,938** today.
- **Annuity example:** $50,000 per year for 4 years at 10%: PV = 50,000 × 3.1699 = **$158,493**.

::: node npv
name: Net Present Value (NPV)
type: Metric
summary: The sum of all project cash flows discounted to today minus the initial investment. A positive NPV means the project creates value at the given discount rate.
aliases: NPV, net present value
part_of: topic_financial_measures
uses: time_value_of_money
related: irr, roi, payback_period, cost_benefit_analysis
bok: ASQ CSSBB II.C.2
requires: time_value_of_money
phase: Define, Control
:::
```formula
NPV = Σ (t = 0..n)  CFₜ ÷ (1 + r)ᵗ          (CF₀ is negative: the investment)
Decision: NPV > 0 → accept;  compare mutually exclusive projects by NPV
```
**Strengths:** it accounts for the timing and size of cash flows and is consistent with maximizing value. **Weaknesses:** it depends on the discount rate and on forecast accuracy, so use [[cost_benefit_analysis|sensitivity analysis]].

{{example:npv_irr_example}}

::: node irr
name: Internal Rate of Return (IRR)
type: Metric
summary: The discount rate at which a project's NPV equals zero. A project is attractive if its IRR exceeds the organization's hurdle rate or cost of capital.
aliases: IRR, internal rate of return
part_of: topic_financial_measures
related: npv, roi
requires: npv
phase: Define, Control
:::
```formula
Find r* such that  Σ CFₜ ÷ (1 + r*)ᵗ = 0       Accept if r* > hurdle rate
```
- IRR is solved iteratively (spreadsheet `IRR()`, numerical root finding). See the computed example under [[npv]].
- **Caveats:** non-conventional cash flows (sign changes) can give multiple IRRs. IRR ignores project scale (a 50% IRR on $10k may be worth less than 20% on $1M). It implicitly assumes reinvestment at the IRR. For ranking, prefer NPV.

::: node roi
name: Return on Investment (ROI)
type: Metric
summary: The net benefit of a project divided by its cost, expressed as a percentage. It is simple and intuitive but ignores timing unless annualized or discounted.
aliases: ROI, return on investment
part_of: topic_financial_measures
related: npv, payback_period, cost_benefit_analysis
phase: Define, Control
:::
```formula
ROI = (Total benefits − Total costs) ÷ Total costs × 100%
```
**Example:** a project costs $120,000 (team time, equipment, training) and delivers $200,000 of validated savings over 4 years. ROI = (200,000 − 120,000) ÷ 120,000 = **66.7%** over 4 years, before discounting.

Always state the time frame, and whether the benefits are discounted, hard or soft ([[hard_vs_soft_savings]]).

::: node payback_period
name: Payback Period
type: Metric
summary: The time needed for cumulative project benefits to recover the initial investment. It is simple and popular for screening, but ignores benefits after payback and (unless discounted) the time value of money.
aliases: Payback, discounted payback
part_of: topic_financial_measures
related: npv, roi
phase: Define, Control
:::
```formula
Payback (even cash flows) = Investment ÷ Annual net cash flow
Discounted payback: same idea using discounted cash flows
```
**Example:** $120,000 investment and $50,000 savings per year gives a payback of **2.4 years**. Discounted at 10%, the cumulative PV reaches $120,000 during year 3 (about 2.9 years). Many organizations want LSS projects to pay back within 12 months.

::: node cost_benefit_analysis
name: Cost-Benefit Analysis
type: Tool
summary: A systematic comparison of all costs (one-time and recurring) and all benefits (hard and soft, quantified where possible) of a project or solution, often summarized as NPV, benefit-cost ratio or payback, with a sensitivity analysis.
aliases: CBA, benefit-cost analysis, benefit cost ratio
part_of: topic_financial_measures
phase: Define, Improve
uses: npv, roi, payback_period
related: solution_selection, business_case
:::
### Steps
1. List the **costs:** one-time (equipment, software, training, team time, downtime during implementation) and recurring (maintenance, licences, extra labour).
2. List the **benefits:** hard (less scrap, overtime, outsourcing, inventory carrying cost; more revenue) and soft (cost avoidance, freed capacity, satisfaction, risk) ([[hard_vs_soft_savings]]).
3. Quantify both over the evaluation horizon, typically 3–5 years.
4. Discount and compute NPV, the **benefit-cost ratio** (BCR = PV benefits ÷ PV costs) and payback.
5. Run a **sensitivity analysis**: vary the key assumptions (volume, savings rate, discount rate) by ±20%, or use [[monte_carlo_simulation|Monte Carlo]], to see whether the decision changes.
6. Add the qualitative factors (strategic fit, risk) and decide.

**In LSS:** used in Define for the [[business_case]] and in Improve to choose between solutions.

::: node hard_vs_soft_savings
name: Hard vs Soft Savings
type: Concept
summary: Hard savings are verifiable reductions in actual spending or increases in revenue that hit the P&L. Soft savings (cost avoidance, freed capacity, productivity, risk reduction) are real but do not directly reduce reported costs unless the freed resources are redeployed or removed.
aliases: Hard savings, soft savings, cost avoidance, financial benefit categories
part_of: topic_financial_measures
related: benefits_validation, finance_partner, cost_benefit_analysis
:::
| Category | Examples | Hits the P&L? |
|---|---|---|
| **Hard: cost reduction** | Less scrap material, fewer overtime hours, cancelled outsourcing, lower warranty payments | Yes |
| **Hard: revenue** | Higher throughput sold, price premium, fewer lost orders | Yes |
| **Cash / working capital** | Inventory reduction (one-time cash), faster collections (DSO) | Cash yes; P&L only through carrying cost and interest |
| **Cost avoidance** | Avoided capital purchase, avoided headcount increase despite growth, avoided regulatory fine | Not directly ("costs that would have happened") |
| **Soft / productivity** | 0.5 FTE of time freed, faster cycle time, better morale | Only if the capacity is used or removed |

**Rules most Finance teams apply:** an agreed baseline before the change; annualized and normalized for volume and price changes; validated by Finance ([[finance_partner]]); counted once (no double counting across projects); usually 12 months of benefit claimed.

**Example:** cutting rework from 6% to 2% on 50,000 units per year at $18 of rework cost each saves 0.04 × 50,000 × 18 = **$36,000 hard** (labour overtime and material). Freed inspection time of 0.3 FTE is **soft** unless the inspector is redeployed to a vacant position.

::: node revenue_and_market_share
name: Revenue Growth & Market Share
type: Metric
summary: Top-line measures. Revenue growth is the period-over-period percentage change in sales; market share is the company's sales as a percentage of total market sales. Better quality and delivery can raise both.
aliases: Revenue growth, market share
part_of: topic_financial_measures
related: profit_margins, customer_loyalty_metrics
:::
```formula
Revenue growth = (Revenueₜ − Revenueₜ₋₁) ÷ Revenueₜ₋₁ × 100%
Market share  = Company sales ÷ Total market sales × 100%
```
**Quality and revenue:** research on business performance, such as the PIMS database studies of the 1970s–80s, associated higher relative perceived quality with higher market share and profitability. Improvement projects affect revenue by reducing lost orders (delivery, defects), freeing capacity to sell, enabling premium pricing, and improving retention ([[customer_loyalty_metrics]]).

::: node profit_margins
name: Profit Margins
type: Metric
summary: Profitability ratios: gross margin, operating margin, net margin and contribution margin. Cost savings flow straight to profit, which is why a dollar saved is often worth many dollars of new sales.
aliases: Gross margin, operating margin, net margin, contribution margin
part_of: topic_financial_measures
related: revenue_and_market_share, hard_vs_soft_savings
:::
```formula
Gross margin       = (Revenue − COGS) ÷ Revenue
Operating margin   = Operating income (EBIT) ÷ Revenue
Net margin         = Net income ÷ Revenue
Contribution margin = (Price − Variable cost) ÷ Price
```
**Savings-to-sales equivalence:** with a 10% net margin, $100,000 of hard savings adds as much profit as $1,000,000 of extra sales. This argument helps sell COPQ projects to executives.

::: node benefits_validation
name: Benefits Validation & Tracking
type: Concept
summary: The Finance-supported process of confirming that a project's claimed benefits actually occurred: compare post-improvement performance with the agreed baseline, normalize for volume and price changes, classify the savings, obtain sign-off and track realization over time.
aliases: Financial validation, savings validation, benefit tracking, benefits realization
part_of: topic_financial_measures
phase: Define, Control
related: finance_partner, hard_vs_soft_savings, project_closure, control_plan
:::
### Steps
1. **Define:** estimate the opportunity and agree the calculation method with Finance.
2. **Measure:** lock the **baseline** (period, data source, volume).
3. **Control:** collect post-improvement data for enough time to show the gain is **stable** (control chart) and **statistically significant** (hypothesis test vs baseline).
4. Compute the annualized benefit: (baseline rate − new rate) × annual volume × unit cost, normalized to the current volume and prices.
5. Classify it (hard, soft, avoidance, cash) and get Finance sign-off.
6. Track realization (often monthly for 12 months) and report it to the steering committee.

**Common errors:** taking the baseline from a bad month; claiming savings that came from a volume drop or price change; counting the same savings in two projects; annualizing from one good week.

<!-- ---------------------------------------------------- cost of quality -->
::: node cost_of_quality
name: Cost of Quality (COQ)
type: Metric
summary: The total cost of achieving quality and of failing to achieve it, classified in the prevention–appraisal–failure (PAF) model: prevention, appraisal, internal failure and external failure costs.
aliases: COQ, PAF model, quality costs, prevention appraisal failure
part_of: topic_cost_of_quality
developed_by: person_feigenbaum
related: copq, hidden_factory, crosby_absolutes, deming_chain_reaction
bok: ASQ CSSBB II.C.2 · IASSC 1.2
phase: Define, Control
:::
```formula
COQ = Cost of good quality (Prevention + Appraisal) + Cost of poor quality (Internal failure + External failure)
```
| Category | Definition | Examples |
|---|---|---|
| [[prevention_costs|Prevention]] | Preventing defects from occurring | Training, FMEA, design reviews, capability studies, poka-yoke, supplier development |
| [[appraisal_costs|Appraisal]] | Finding defects by measuring and evaluating | Inspection, testing, audits, calibration, test equipment |
| [[internal_failure_costs|Internal failure]] | Defects found **before** delivery | Scrap, rework, re-inspection, downgrades, downtime, failure analysis |
| [[external_failure_costs|External failure]] | Defects found **after** delivery | Warranty, returns, complaints, recalls, liability, lost customers |

### Worked example (annual, mid-size manufacturer, sales $80M)
| Category | Items | $ |
|---|---|---|
| Prevention | Training $120k, FMEA/APQP $60k, PM $90k | 270,000 |
| Appraisal | Inspectors $650k, lab tests $210k, calibration $40k | 900,000 |
| Internal failure | Scrap $1.1M, rework $700k, downtime $300k | 2,100,000 |
| External failure | Warranty $1.3M, returns handling $250k, penalties $150k | 1,700,000 |
| **Total COQ** | | **4,970,000 (6.2% of sales)** |

Failure costs ($3.8M) are about 76% of COQ. Shifting money into prevention typically lowers the total. That is the modern view: the **optimum is near zero defects**, not at some "acceptable quality level".

### Typical magnitude
Published estimates of COQ vary widely, often from a few percent to over 20% of sales, and are usually underestimated because hidden costs are left out. A frequently quoted Six Sigma rule of thumb links COPQ to sigma level (very roughly 25–40% of sales at 3σ and under 1% at 6σ). Treat it as an illustration, not a law.

::: node copq
name: Cost of Poor Quality (COPQ)
type: Metric
summary: The costs that would disappear if every activity were performed right the first time: internal and external failure costs plus hidden costs such as lost sales, expediting, excess inventory and capacity, and damaged reputation.
aliases: COPQ, cost of poor quality, price of nonconformance, iceberg of quality costs
part_of: topic_cost_of_quality
is_a: cost_of_quality
related: hidden_factory, project_identification, business_case
phase: Define, Control
:::
### The iceberg
- **Visible (above water):** scrap, rework, warranty, returns, inspection.
- **Hidden (below water):** lost customers and sales, expediting and premium freight, excess inventory and floor space, overtime, extra capacity, engineering changes, late-delivery penalties, management time on firefighting, employee frustration.

### Estimating COPQ for a project
1. List the failure modes of the Y (for example a late or incorrect order).
2. For each, estimate frequency × cost per occurrence (labour, material, freight, credits, lost margin).
3. Validate the estimate with Finance ([[finance_partner]]).

**Example:** 1,200 incorrect shipments per year × ($85 reshipping + $40 handling + $60 credits) = $222,000. If 5% of affected customers leave, at $3,000 of annual margin each, there is a further hidden cost of about $180,000. The COPQ of about $400,000 justifies a DMAIC project.

::: node prevention_costs
name: Prevention Costs
type: Metric
summary: Costs incurred to keep defects from happening in the first place, such as quality planning, training, design reviews, FMEA, process capability studies, mistake-proofing, preventive maintenance and supplier development.
aliases: Prevention cost
part_of: topic_cost_of_quality
is_a: cost_of_quality
phase: Define, Control
:::
Prevention is the highest-leverage category. One dollar here typically avoids several in appraisal and failure, which is the core of [[crosby_absolutes|Crosby's]] "the system of quality is prevention". Examples: [[fmea]], [[poka_yoke]], [[design_review|design reviews]], [[training_plan|training]], [[planned_maintenance]], [[capability_study_steps|capability studies]], supplier audits and development.

::: node appraisal_costs
name: Appraisal Costs
type: Metric
summary: Costs of measuring, evaluating or auditing products and processes to confirm conformance, such as incoming, in-process and final inspection, testing, audits, calibration and test equipment.
aliases: Appraisal cost, inspection cost
part_of: topic_cost_of_quality
is_a: cost_of_quality
phase: Define, Control
:::
Appraisal finds defects but does not prevent them. Deming's point 3 urges ending dependence on mass inspection ([[deming_14_points]]). Reduce appraisal by improving capability (high [[cpk|Cpk]] allows sampling instead of 100% inspection) and by moving to [[source_inspection]].

::: node internal_failure_costs
name: Internal Failure Costs
type: Metric
summary: Costs of defects found before the product or service reaches the customer, such as scrap, rework, re-inspection, retesting, downgrading, downtime caused by quality problems and failure analysis.
aliases: Internal failure cost, scrap and rework
part_of: topic_cost_of_quality
is_a: cost_of_quality
related: hidden_factory, first_pass_yield
phase: Define, Control
:::
Internal failures consume capacity (the [[hidden_factory]]), lengthen lead times and drive overtime. They show up in the gap between [[first_pass_yield|first-pass yield]] and final yield.

::: node external_failure_costs
name: External Failure Costs
type: Metric
summary: Costs of defects found after delivery, such as warranty claims, returns, complaint handling, field service, recalls, product liability, penalties and, above all, lost customers and reputation.
aliases: External failure cost, warranty cost
part_of: topic_cost_of_quality
is_a: cost_of_quality
related: case_takata_airbags, case_samsung_note7
phase: Define, Control
:::
External failures are usually the most expensive per defect, because the failure has travelled through the whole value chain to the customer. The extreme cases are recalls such as [[case_samsung_note7|Galaxy Note 7]] and [[case_takata_airbags|Takata]]. The "1-10-100 rule" of thumb says a defect costs roughly 1 to prevent, 10 to correct internally and 100 after it reaches the customer. It illustrates escalation; it is not an exact ratio.

::: node hidden_factory
name: Hidden Factory
type: Concept
summary: The unseen, unplanned work (rework loops, re-inspection, workarounds, expediting) that consumes capacity because work was not done right the first time. It is revealed by comparing first-pass yield or rolled throughput yield with final yield.
aliases: Hidden plant, rework loops, invisible factory
part_of: topic_cost_of_quality
developed_by: person_feigenbaum
related: rolled_throughput_yield, first_pass_yield, copq, internal_failure_costs
:::
### Why it is hidden
Traditional **final yield** counts only units scrapped at the end. Units that were reworked and eventually passed look "good", so the rework capacity, time and cost are invisible in the yield metric.

### Example
A 4-step process ships 98% good units (final yield). But step yields first time through are 92%, 95%, 90% and 96%:

- RTY = 0.92 × 0.95 × 0.90 × 0.96 = **0.755**;
- so about **24.5%** of units needed at least one rework loop, the hidden factory;
- a reported yield of 98% hides the fact that about a quarter of the units needed extra work.

See [[rolled_throughput_yield]]. Feigenbaum estimated the "hidden plant" at 15–40% of capacity in typical plants of his time.

### Why it matters for Lean
Rework loops add WIP and variation, so lead time increases ([[littles_law]]). Eliminating the hidden factory frees capacity without capital investment.
