<!-- domain: define -->
# Define Phase

<!-- ----------------------------------------------------------------- VOC -->
::: node voice_of_customer
name: Voice of the Customer (VOC)
type: Concept
summary: The customers' stated and unstated needs, expectations and preferences, captured systematically and translated into measurable critical-to-quality requirements (CTQs) that drive project goals and designs.
aliases: VOC, voice of customer, customer requirements
part_of: topic_voc
phase: Define
contrasts_with: voice_of_process
feeds: ctq_tree, qfd, kano_model
uses: voc_data_collection, affinity_diagram
related: customer, voice_of_business
bok: ASQ CSSBB IV.A · IASSC 1.1
:::
### The VOC process
1. **Identify and segment customers** ([[customer_identification]], [[customer_segmentation]]).
2. **Collect VOC** with reactive and proactive methods ([[voc_data_collection]]).
3. **Organize** verbatim comments into themes ([[affinity_diagram]]).
4. **Translate** each theme into a customer need, then into measurable **[[ctq|CTQs]]** with targets and specification limits ([[ctq_tree]]).
5. **Prioritize** the needs ([[kano_model]], importance ratings, [[qfd|QFD]]).
6. **Validate** with customers ("did we hear you right?").

### VOC translation table (example: B2B invoicing)
| Customer verbatim | Key issue | Need | CTQ (measurable) | Specification |
|---|---|---|---|---|
| "Your invoices are a nightmare to reconcile." | Invoice accuracy | Invoices match our PO exactly | % invoices with ≥1 field mismatch vs PO | ≤ 0.5% |
| "We never know when it'll arrive." | Predictability | Know the delivery date at order | Promise-date accuracy (days late) | 95% within ±1 day |
| "Calling you takes forever." | Responsiveness | Quick answers | Time to answer + first-contact resolution | ≤ 60 s; FCR ≥ 85% |

### Pitfalls
- Assuming you know what customers want: talk to them and observe them.
- Listening only to complainers. Complaint data under-represents silent, defecting customers.
- Collecting verbatims but never converting them into measurable CTQs.

::: node customer_identification
name: Customer Identification
type: Tool
summary: Determining all the customers of a process (external and internal, direct and downstream, payers and users) using SIPOC and value-chain thinking, so that no important set of requirements is missed.
aliases: Identifying customers
part_of: topic_voc
phase: Define
uses: sipoc
related: customer, stakeholders, customer_segmentation
bok: ASQ CSSBB IV.A.1
:::
**Questions to ask:** Who receives the process output? Who uses it? Who pays for it? Who judges its quality? Who is affected if it fails? Who is next in the value chain?

**Example (hospital lab test):** ordering physician (needs a fast, accurate result), nurse (needs simple collection instructions), patient (needs minimal discomfort and a quick diagnosis), insurer (needs correct coding), regulator (needs compliance and traceability).

::: node customer_segmentation
name: Customer Segmentation
type: Tool
summary: Grouping customers whose needs, value or behaviour are similar (by size, product, channel, region, usage or needs) so that VOC is collected and CTQs are defined for each segment rather than for an average customer who does not exist.
aliases: Market segmentation, customer segments
part_of: topic_voc
phase: Define
related: customer_identification, voice_of_customer, stratification
bok: ASQ CSSBB IV.A.1
:::
**Common segmentation bases:** customer type (OEM, distributor, end user) · size or revenue (strategic accounts vs long tail) · product line · channel (online, store, phone) · geography · needs-based (price-sensitive vs speed-sensitive).

**Why it matters:** a distributor may value full-pallet delivery accuracy, while a repair shop values next-day single-part delivery. One CTQ set for both would serve neither. Segmentation is also a form of [[stratification]] of VOC data.

::: node voc_data_collection
name: VOC Data Collection Methods
type: Tool
summary: The reactive (complaints, returns, warranty, service logs, social media) and proactive (surveys, interviews, focus groups, gemba observation, customer visits) methods for gathering customer needs, with their strengths, weaknesses and biases.
aliases: Surveys, interviews, focus groups, customer observation, complaint analysis
part_of: topic_voc
phase: Define
uses: survey_design
related: voice_of_customer, sampling_bias
bok: ASQ CSSBB IV.A.2
:::
| Method | Best for | Strengths | Weaknesses |
|---|---|---|---|
| **Complaints, returns, warranty** | Known dissatisfiers | Existing data, real problems | Only vocal, dissatisfied customers; lagging |
| **Surveys** | Quantifying importance and satisfaction | Large samples, statistical analysis | Shallow; response and non-response bias; question wording effects |
| **One-to-one interviews** | Deep understanding, B2B | Rich, probing, uncovers the "why" | Time-consuming, small samples, interviewer bias |
| **Focus groups** | Exploring reactions and ideas | Interaction sparks insights | Dominant voices, groupthink, small samples |
| **Observation / gemba / ethnography** | Unstated needs, actual behaviour | Reveals what people *do*, not what they say | Time, observer effect (Hawthorne) |
| **Customer visits / audits** | B2B relationships | Context, trust | Costly |
| **Social media / online reviews** | Emerging issues | Real-time, unprompted | Unrepresentative, noisy |
| **Mystery shopping** | Service delivery | Objective experience | Limited samples |

**Combine methods:** qualitative methods (interviews, observation) find *what* matters; quantitative surveys measure *how much* and for *whom*.

::: node survey_design
name: Survey Design
type: Tool
summary: Designing questionnaires that yield valid, reliable customer data: clear objectives, a representative sampling frame, adequate sample size, neutral single-concept questions, appropriate scales, piloting, and checks for non-response bias.
aliases: Questionnaire design, Likert scale, survey sample size
part_of: topic_voc
phase: Define, Measure
uses: sample_size_determination, sampling_methods
related: voc_data_collection, measurement_scales, net_promoter_score
:::
### Steps
1. Define the objectives and the decisions the survey will inform.
2. Define the population and the **sampling frame**; choose a sampling method ([[sampling_methods]]).
3. Determine the **sample size** (proportion estimate): n = z²·p(1−p) ÷ E². For a ±5% margin at 95% confidence with p = 0.5, n = 1.96² × 0.25 ÷ 0.05² ≈ **385** completed responses. Inflate for the expected response rate (385 ÷ 0.25 = 1,540 invitations).
4. Write the questions: simple, specific, one concept per question, neutral wording.
5. Choose the scales: Likert (5 or 7 points: strongly disagree → strongly agree), 0–10 ([[net_promoter_score|NPS]]), semantic differential, ranking, open-ended.
6. **Pilot** with 5–10 people; fix confusing items.
7. Administer, track the response rate, send reminders.
8. Analyze: check non-response bias (compare early vs late respondents, or respondents vs population), and treat ordinal data properly ([[measurement_scales]]).

### Bad vs good questions
| Bad | Problem | Better |
|---|---|---|
| "How satisfied are you with our fast and friendly service?" | Leading, double-barrelled | "How satisfied are you with the speed of service?" + a separate question on friendliness |
| "Don't you agree the new portal is easier?" | Leading | "How easy or difficult was it to place your order on the portal?" |
| "Do you never not receive late deliveries?" | Double negative | "In the last 3 months, how many deliveries arrived late?" |

::: node kano_model
name: Kano Model
type: Tool
summary: Noriaki Kano's model classifying customer requirements by how their fulfilment affects satisfaction. Must-be (basic) needs cause dissatisfaction when absent; one-dimensional (performance) needs scale linearly; attractive needs (delighters) cause delight when present; plus indifferent and reverse attributes.
aliases: Kano analysis, Kano diagram, must-be one-dimensional attractive, delighters
part_of: topic_voc
phase: Define
developed_by: person_kano
feeds: ctq, qfd
related: voice_of_customer, quality_definition
bok: ASQ CSSBB IV.A.3
:::
### Categories
| Category | If present | If absent | Example (hotel) |
|---|---|---|---|
| **Must-be (basic)** | Taken for granted, no extra satisfaction | Strong dissatisfaction | Clean room, working shower |
| **One-dimensional (performance)** | More is better | Less is worse | Wi-Fi speed, check-in speed |
| **Attractive (delighter)** | Delight | No dissatisfaction (not expected) | Personalized welcome, free upgrade |
| **Indifferent** | No effect | No effect | Brand of the pen on the desk |
| **Reverse** | Dissatisfaction (for some segments) | Satisfaction | Intrusive "smart" room voice assistant |

**Dynamics:** attributes decay over time, from delighter to performance to must-be. Free Wi-Fi in hotels was once a delighter and is now a must-be.

### Kano questionnaire
For each feature, ask a **functional** question ("How do you feel if the hotel has fast Wi-Fi?") and a **dysfunctional** one ("…if it does not?"). Answers: Like / Expect (must-be) / Neutral / Can live with / Dislike. Classify with the evaluation table:

| Functional ↓ / Dysfunctional → | Like | Expect | Neutral | Live with | Dislike |
|---|---|---|---|---|---|
| **Like** | Q | A | A | A | O |
| **Expect** | R | I | I | I | M |
| **Neutral** | R | I | I | I | M |
| **Live with** | R | I | I | I | M |
| **Dislike** | R | R | R | R | Q |

A = attractive, O = one-dimensional, M = must-be, I = indifferent, R = reverse, Q = questionable answer.

**Satisfaction coefficients** (Berger et al.): better = (A + O) ÷ (A + O + M + I); worse = −(O + M) ÷ (A + O + M + I).

### Implications for Six Sigma
- Must-be CTQs need very high conformance (high sigma). Failures are punished hard, and success earns no praise.
- Performance CTQs justify continuous improvement.
- Delighters differentiate, and are usually a DFSS / innovation topic.

{{example:kano_figure}}

::: node ctq
name: Critical to Quality (CTQ)
type: Concept
summary: A measurable product or process characteristic, derived from a customer need, whose performance standard (target and specification limits) must be met to satisfy the customer. Related "CTx" variants include critical to cost, delivery and safety.
aliases: CTQ, critical-to-quality, CTx, CTC, CTD, critical to cost, critical to delivery
part_of: topic_voc
phase: Define, Measure
related: ctq_tree, specification_limits, operational_definition, y_equals_f_x, defect
bok: ASQ CSSBB IV.A.3 · IASSC 1.2
:::
### A complete CTQ specifies
1. **Characteristic:** what is measured (for example "time from order to delivery").
2. **Operational definition:** how, where and when it is measured ([[operational_definition]]).
3. **Target:** the ideal value (for example 24 h).
4. **Specification limits:** LSL and/or USL (for example USL = 48 h) ([[specification_limits]]).
5. **Defect definition:** a delivery later than 48 h is a defect.

### CTx family
- **CTQ:** critical to quality (performance, accuracy).
- **CTD:** critical to delivery (time, quantity).
- **CTC:** critical to cost (price, total cost of ownership).
- **CTS:** critical to safety (in some organizations also "satisfaction").

In a project, one CTQ usually becomes the **primary metric** (the project Y) ([[project_metrics]]).

::: node ctq_tree
name: CTQ Tree
type: Tool
summary: A tree diagram that breaks a broad customer need into specific drivers and then into measurable CTQs with specifications, translating vague VOC into project-ready metrics.
aliases: CTQ tree, critical to quality tree, need-driver-CTQ tree
part_of: topic_voc
phase: Define
is_a: tree_diagram
uses: voice_of_customer
produces: ctq
requires: voice_of_customer, ctq
:::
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

::: node qfd
name: Quality Function Deployment (QFD) / House of Quality
type: Tool
summary: A structured planning method, developed by Yoji Akao, that translates customer requirements (WHATs) into technical requirements (HOWs) through a relationship matrix (the House of Quality), producing prioritized, measurable design targets. It can cascade through four phases from product planning to production.
aliases: QFD, House of Quality, HOQ, four-phase QFD
part_of: topic_voc
phase: Define, Improve
developed_by: person_akao
uses: voice_of_customer, matrix_diagram, kano_model
related: dfss, dmadv, functional_requirements, pugh_matrix
bok: ASQ CSSBB IV.A.3, IX
requires: voice_of_customer, ctq, matrix_diagram
:::
### The House of Quality: rooms
1. **Customer requirements (WHATs)** with **importance** ratings (1–5), from VOC.
2. **Technical requirements (HOWs):** measurable design characteristics.
3. **Relationship matrix:** strength of each WHAT–HOW relationship (9 strong, 3 moderate, 1 weak, blank none).
4. **Roof (correlation matrix):** synergies (+) and conflicts (−) between HOWs.
5. **Planning matrix / competitive assessment:** customer ratings of you vs competitors, target levels, sales points.
6. **Technical priorities:** Σ (importance × relationship) for each HOW, plus targets and technical benchmarks.

### Worked example: a takeaway coffee cup
| WHAT (importance) | Insulation (R-value) | Outer surface temp | Lid opening design | Material cost |
|---|---|---|---|---|
| Keeps coffee hot (5) | 9 | 3 | 3 | 1 |
| Doesn't burn hand (4) | 9 | 9 | – | 1 |
| Drink without spilling (3) | – | – | 9 | – |
| Cheap (2) | 3 | 1 | 1 | 9 |
| **Technical importance** | 5·9+4·9+2·3 = **87** | 15+36+2 = **53** | 15+27+2 = **44** | 5+4+18 = **27** |
| **Relative weight** | **41%** | 25% | 21% | 13% |

Insulation is the key design lever. The roof shows a conflict between insulation and cost (−), which must be resolved, for example with a double-wall paper design.

### Four-phase QFD
Product planning (customer → design requirements) → part deployment (design → part characteristics) → process planning (part characteristics → process parameters) → production planning (process parameters → control plans). The HOWs of each house become the WHATs of the next.

**Pitfalls:** houses that grow too large (keep it focused); invented relationships without data; no follow-through into specifications.

::: node voice_of_business
name: Voice of the Business (VOB)
type: Concept
summary: The organization's requirements of a process (profitability, cost, growth, compliance, risk, capacity and strategic goals), which must be balanced with the voice of the customer when setting project goals and choosing solutions.
aliases: VOB, voice of the business, voice of the employee, VOE
part_of: topic_voc
phase: Define
contrasts_with: voice_of_customer
related: business_case, project_identification, voice_of_process
:::
**The "voices" of LSS:**
- **VOC:** what customers need ([[voice_of_customer]]).
- **VOB:** what the business needs (margin, cost per unit, regulatory compliance, strategic growth).
- **VOP:** what the process actually delivers ([[voice_of_process]]).
- **VOE:** what employees need (safe, meaningful, efficient work) and their improvement ideas.

**Balancing them:** customers want faster delivery (VOC); the business wants lower inventory (VOB). A good solution, such as pull with a [[supermarket]] and shorter changeovers, satisfies both. A solution that serves only one voice (for example adding inventory) usually fails the other.

<!-- ------------------------------------------------------------ charter -->
::: node business_case
name: Business Case
type: Concept
summary: The section of the charter that explains why the project matters now: its link to strategy and customers, the cost of the problem (COPQ), the expected benefits, and the consequences of not acting.
aliases: Business case statement, project rationale
part_of: topic_charter
phase: Define
feeds: project_charter
uses: copq, cost_benefit_analysis, voice_of_business
bok: ASQ CSSBB IV.B.1 · IASSC 1.3
:::
**A good business case answers:** Why this project? Why now? Which strategic objective or KPI does it support? What is the problem costing us (money, customers, risk)? What happens if we do nothing?

**Example:** "Invoice errors are the top reason for customer payment delays (38% of disputes). They cost about $320k a year in rework and credits and add 9 days to DSO, tying up about $1.1M in working capital. Reducing errors supports this year's strategic objective 'Easy to do business with' (OTD and DSO targets on the X-matrix) and is a prerequisite for the planned e-invoicing rollout."

::: node project_charter
name: Project Charter
type: Tool
summary: The one-to-two-page founding document of a project, agreed between the team and the sponsor. It states the business case, problem and goal statements, scope, metrics, team and roles, milestones, constraints and risks, and is signed at the Define tollgate.
aliases: Charter, team charter, project charter template
part_of: topic_charter
phase: Define
uses: business_case, problem_statement, goal_statement, project_scope, project_metrics
related: tollgate_review, project_sponsor, sipoc
bok: ASQ CSSBB IV.B.5 · IASSC 1.3
requires: problem_statement, goal_statement, business_case, project_scope
:::
### Charter elements
| Element | Content |
|---|---|
| Title | Short, action-oriented, solution-neutral ("Reduce invoice error rate") |
| Business case | Why it matters ([[business_case]]) |
| Problem statement | What, where, when, how big, impact ([[problem_statement]]) |
| Goal statement | SMART target for the primary metric ([[goal_statement]]) |
| Scope | In/out, process start and end points ([[project_scope]], [[in_out_frame]]) |
| Metrics | Primary Y, secondary and consequential metrics, baseline ([[project_metrics]]) |
| Expected benefits | Estimated financial and customer benefits (validated later) |
| Team | Sponsor, champion, process owner, BB/GB, members, % time ([[team_roles]]) |
| Milestones | Tollgate dates for D, M, A, I, C |
| Constraints and assumptions | Budget, IT freeze, regulatory limits |
| Risks | Key risks and mitigations |
| Approvals | Sponsor and process owner signatures, date |

### Tips
- The charter is a **living document**: update it as Measure and Analyze reveal the truth, and re-sign significant changes.
- Write it with the team, not alone.
- If you cannot write a clear problem statement, the project is not ready.

::: node problem_statement
name: Problem Statement
type: Tool
summary: A concise, factual description of the problem (what is wrong, where, since when, how much, and its impact) stated in measurable terms without assigning a cause, blame or solution.
aliases: Problem definition, problem description
part_of: topic_charter
phase: Define
feeds: project_charter
related: goal_statement, is_is_not_analysis
bok: ASQ CSSBB IV.B.2 · IASSC 1.3
:::
### The elements (what, where, when, how big, impact)
- **What** is the problem (the Y and its defect definition)?
- **Where** does it occur (process, location, product)?
- **When** did it start, or over what period has it been observed?
- **How big** is it (baseline magnitude and trend)?
- **What is the impact** (customers, cost, risk)?

### Good vs bad
| Bad | Why it's bad |
|---|---|
| "We need a new ERP system to fix invoicing." | Contains a solution |
| "Invoicing staff are careless." | Blames people, assumes a cause |
| "Customers are unhappy with invoices." | Vague, not measurable |
| **Good:** "Since January 2025, 6.2% of invoices issued by the Lyon AP office (≈310 per month) contain at least one error versus the customer's PO, causing ≈ $27k/month in rework and credits and delaying collection by 9 days on average." | Factual, measurable, scoped, impact quantified |

::: node goal_statement
name: Goal Statement
type: Tool
summary: A SMART statement (Specific, Measurable, Achievable, Relevant, Time-bound) of the project's target improvement in the primary metric, often with constraints on the secondary metrics. For example "reduce X from baseline to target by date".
aliases: SMART goal, objective statement, project goal
part_of: topic_charter
phase: Define
feeds: project_charter
related: problem_statement, project_metrics
bok: ASQ CSSBB IV.B.3
:::
**Template:** *Reduce/increase [primary metric] from [baseline] to [target] by [date], without [harming secondary metric].*

**Example:** "Reduce the invoice error rate from 6.2% to ≤ 1.5% by 30 June 2026, without increasing the processing cost per invoice."

### Setting the target
- **Rule of thumb:** reduce the gap between the baseline and the best possible (entitlement or benchmark) by about **50%** in one project.
- Use benchmarks ([[benchmarking]]), customer specifications, or the business need (VOB).
- Avoid arbitrary targets without a method (Deming's warning). The DMAIC project *is* the method.
- Revisit the goal after Measure, when the true baseline is known.

::: node project_scope
name: Project Scope
type: Concept
summary: The boundaries of the project: process start and end points, products, locations, customers, time periods and organizational units included and excluded, set narrow enough to finish in about 3–6 months and wide enough to matter.
aliases: Scope, scoping, project boundaries
part_of: topic_charter
phase: Define
uses: in_out_frame, sipoc
related: scope_creep, ctq_tree, pareto_chart
bok: ASQ CSSBB IV.B.4
:::
### Scoping techniques
- Define the **start and end points** on the [[sipoc|SIPOC]] ("from PO received to invoice sent").
- Use a [[pareto_chart|Pareto chart]] and [[stratification]] to focus on the biggest contributors ("errors on the top 3 customer accounts account for 70%").
- Use a [[ctq_tree]] to pick one CTQ.
- Use the [[in_out_frame]] to make the boundaries explicit.

### Too big vs too small
- **Too big:** several Ys, several processes, a multi-year timeline, "improve customer satisfaction". Split it into a programme of projects.
- **Too small:** an obvious solution, low impact. Do it as a just-do-it or a kaizen.

::: node in_out_frame
name: In/Out of Scope Frame
type: Tool
summary: A visual scoping tool. The team writes potential scope items on sticky notes and places them inside a drawn frame (in scope), outside it (out of scope) or on the border (to be decided by the sponsor).
aliases: In-frame out-of-frame, scope frame, in/out list
part_of: topic_charter
phase: Define
related: project_scope, scope_creep
:::
**Example (invoice error project):**
- **In:** invoices from the Lyon office; product and service invoices; errors in customer, PO, price, quantity, tax fields.
- **Out:** credit-note process; collections; ERP replacement; other offices (later replication).
- **On the frame (sponsor to decide):** e-invoicing portal errors; invoices to government customers.

Quick, visual and participative. It also makes later scope creep easy to spot: "that was outside the frame".

::: node scope_creep
name: Scope Creep
type: Concept
summary: The uncontrolled expansion of a project's scope after it starts (new goals, processes or deliverables added without adjusting time, resources or charter), a leading cause of late and failed improvement projects.
aliases: Scope drift, mission creep
part_of: topic_charter
contrasts_with: project_scope
related: in_out_frame, project_charter, tollgate_review
:::
**Causes:** a vague charter, eager stakeholders adding "while you're at it…" requests, interesting side problems found in Measure and Analyze, and a sponsor who does not protect the scope.

**Prevention:** a signed charter with explicit in/out lists, formal change control (scope changes approved by the sponsor with revised dates), a **parking lot** for out-of-scope ideas (which become candidates for future projects), and tollgate reviews that check scope.

::: node sipoc
name: SIPOC
type: Tool
summary: A high-level process map listing Suppliers, Inputs, the Process in 4–7 major steps, Outputs and Customers (often with requirements). It is used in Define to agree process boundaries, identify customers and inputs, and frame the project.
aliases: SIPOC diagram, COPIS, high-level process map
part_of: topic_charter
phase: Define, Measure
produces: project_scope
related: process, process_mapping, customer_identification, value_stream_map
bok: ASQ CSSBB V.A · IASSC 2.1
:::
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
- Keep it high level. The detail comes later in [[process_mapping]] and [[value_stream_map|VSM]].
- The SIPOC often reveals unknown customers, unclear start and end points, or inputs with no defined requirements, all of which are common sources of defects.
- **COPIS** is the same tool built from the customer backwards, which emphasizes customer focus.

::: node project_metrics
name: Project Metrics (Primary, Secondary, Consequential)
type: Concept
summary: The measures that judge a project. The primary metric is the project Y the goal targets; secondary metrics track other important outcomes; consequential (counterbalancing) metrics ensure that improving the Y does not harm something else; plus the financial metric.
aliases: Primary metric, secondary metric, consequential metric, counterbalancing metric, project Y
part_of: topic_charter
phase: Define
related: goal_statement, kpi, y_equals_f_x, operational_definition
bok: ASQ CSSBB IV.B.4
:::
| Metric type | Example (call centre: reduce average handle time) |
|---|---|
| **Primary (Y)** | Average handle time (AHT) in minutes: baseline 9.2, target ≤ 7.0 |
| **Secondary** | Calls per agent per hour |
| **Consequential / counterbalancing** | First-contact resolution (must not fall below 80%), customer satisfaction, repeat calls within 7 days |
| **Financial** | Cost per call; annual labour savings |

**Why consequential metrics matter:** cutting handle time by rushing customers would raise repeat calls and lower satisfaction. Without a counterbalance, the project could "succeed" while hurting the business.

Each metric needs an [[operational_definition]], a data source, a baseline and an owner.

::: node tollgate_review
name: Tollgate Review
type: Concept
summary: A formal checkpoint at the end of each DMAIC phase where the team presents its deliverables and evidence to the sponsor and champion, who decide to proceed, rework or stop the project.
aliases: Tollgate, phase gate, stage gate review, tollgate checklist
part_of: topic_charter
related: dmaic, champion, project_sponsor, project_charter
:::
### Purpose
Verify phase deliverables and the quality of evidence, keep the sponsor engaged, remove barriers, confirm the business case, and decide: **go / recycle / redirect / kill**.

### Typical tollgate questions
| Phase | Key questions |
|---|---|
| Define | Is the problem clearly stated, measurable and important? Scope agreed? Team and time committed? |
| Measure | Is the Y operationally defined? Did the measurement system pass MSA? Is the baseline representative? Is the process stable? |
| Analyze | Which root causes are *verified* with data? How much of the variation do they explain? |
| Improve | Does the solution address the verified causes? Pilot results statistically significant? Risks (FMEA) mitigated? |
| Control | Control plan with owners in place? Gains sustained and stable? Benefits validated by Finance? Handover done? |

**Format:** a short storyboard or A3, data-driven, 30–60 minutes, with decisions and actions recorded. Killing a project at a tollgate (for example when the baseline shows no real problem) is a success of the process, not a failure.

<!-- -------------------------------------------------- project management -->
::: node work_breakdown_structure
name: Work Breakdown Structure (WBS)
type: Tool
summary: A hierarchical decomposition of the total project work into deliverables and smaller work packages that can be estimated, scheduled, assigned and controlled, following the 100% rule.
aliases: WBS
part_of: topic_project_management
phase: Define
is_a: tree_diagram
feeds: gantt_chart, critical_path_method
bok: ASQ CSSBB IV.C
:::
**100% rule:** the WBS includes all the work of the project and nothing more. Children sum to their parent.

**Example (DMAIC project WBS, level 2–3):**
```text
1 Define      1.1 Charter  1.2 SIPOC  1.3 VOC/CTQ  1.4 Stakeholder & comms plan
2 Measure     2.1 Detailed map/VSM  2.2 Data collection plan  2.3 MSA  2.4 Baseline & capability
3 Analyze     3.1 Cause generation  3.2 Data analysis  3.3 Root-cause verification
4 Improve     4.1 Solution design  4.2 DOE/optimization  4.3 Pilot  4.4 Implementation plan
5 Control     5.1 Control plan  5.2 SOPs & training  5.3 Handoff  5.4 Benefits validation
```
Work packages should be small enough to estimate and assign, typically 8–80 hours.

::: node gantt_chart
name: Gantt Chart
type: Chart
summary: A bar chart showing project tasks against a time scale (start, duration, finish, dependencies, milestones and progress), used to plan and track the project schedule.
aliases: Gantt, project schedule, milestone chart
part_of: topic_project_management
phase: Define
uses: work_breakdown_structure
related: critical_path_method, pert
bok: ASQ CSSBB IV.C
:::
Developed by Henry Gantt in the 1910s. **Shows:** each task as a horizontal bar (length = duration), dependencies (arrows), milestones (diamonds such as tollgates), progress (shaded portion) and the "today" line.

**Strengths:** easy to read and communicate. **Limitations:** it does not show the critical path or task interdependencies as clearly as a network diagram ([[critical_path_method|CPM]]), and it can become cluttered with many tasks.

**Example:** five DMAIC phase bars over 20 weeks, with tollgate diamonds at weeks 3, 8, 12, 17 and 20, and overlapping Improve/Control bars for piloting while drafting the control plan.

::: node critical_path_method
name: Critical Path Method (CPM)
type: Tool
summary: A scheduling method that models tasks and dependencies as a network, computes earliest and latest start and finish times with forward and backward passes, and identifies the critical path: the longest path, whose zero-slack tasks determine the project duration.
aliases: CPM, critical path, forward pass, backward pass, slack, float
part_of: topic_project_management
phase: Define
uses: activity_network_diagram, work_breakdown_structure
related: pert, gantt_chart, critical_chain_project_management
bok: ASQ CSSBB IV.C
:::
### Calculations
```formula
Forward pass:  ES = max(EF of predecessors);  EF = ES + duration
Backward pass: LF = min(LS of successors);    LS = LF − duration
Total float (slack) = LS − ES = LF − EF       Critical tasks: float = 0
```
### Schedule compression
- **Crashing:** add resources to critical tasks (costs money).
- **Fast-tracking:** overlap critical tasks (adds risk).

Shortening a non-critical task does not shorten the project.

{{example:cpm_pert_example}}

::: node pert
name: PERT (Program Evaluation and Review Technique)
type: Tool
summary: A network scheduling technique that uses three time estimates per task (optimistic a, most likely m, pessimistic b) to compute expected durations te = (a + 4m + b)/6 and variances ((b − a)/6)², so the probability of finishing by a deadline can be estimated.
aliases: PERT, three-point estimate, beta distribution estimate
part_of: topic_project_management
phase: Define
extends: critical_path_method
related: activity_network_diagram, monte_carlo_simulation
bok: ASQ CSSBB IV.C
:::
```formula
tₑ = (a + 4m + b) / 6          σ_task = (b − a) / 6          σ²_path = Σ σ²_task (critical path)
P(finish ≤ D) ≈ Φ( (D − Σtₑ) / σ_path )
```
Developed in 1958 for the US Navy's Polaris missile programme. **Assumptions:** task times follow a beta distribution, and the critical path dominates. Near-critical paths can make PERT optimistic; [[monte_carlo_simulation|Monte Carlo]] scheduling fixes this. See the computed example under [[critical_path_method]].

::: node project_risk_management
name: Project Risk Management
type: Tool
summary: Identifying, assessing (probability × impact), responding to (avoid, transfer, mitigate, accept) and monitoring the risks that could prevent the project from meeting its goals, usually documented in a risk register.
aliases: Risk register, risk matrix, project risk
part_of: topic_project_management
phase: Define, Improve
uses: pdpc
related: risk_analysis_mitigation, fmea
bok: ASQ CSSBB IV.C
:::
### Risk register example
| Risk | P (1–5) | I (1–5) | Score | Response | Owner |
|---|---|---|---|---|---|
| Key SME unavailable during Measure | 3 | 4 | 12 | Mitigate: book their time in the charter; train a backup | BB |
| IT cannot extract historical data | 4 | 3 | 12 | Mitigate: manual sample via check sheet | IT lead |
| Union objects to new standard work | 2 | 5 | 10 | Avoid / mitigate: involve the union rep in design | Sponsor |
| Seasonal volume drop distorts the baseline | 3 | 2 | 6 | Accept: normalize per unit | BB |

**Responses to threats:** avoid (change the plan), transfer (contract, insurance), mitigate (reduce P or I), accept (with contingency). **Opportunities:** exploit, share, enhance, accept.

::: node earned_value_management
name: Earned Value Management (EVM)
type: Tool
summary: A project control method that compares planned value (PV), earned value (EV, the budgeted cost of work actually done) and actual cost (AC) to measure schedule and cost performance (SV, CV, SPI, CPI) and forecast the final cost.
aliases: EVM, earned value, SPI, CPI
part_of: topic_project_management
related: gantt_chart, project_risk_management
phase: Define
:::
```formula
SV = EV − PV      SPI = EV / PV      (schedule)
CV = EV − AC      CPI = EV / AC      (cost)
EAC = BAC / CPI   (estimate at completion, if the current cost performance continues)
```
**Example:** BAC = $100k. At month 3: PV = $40k, EV = $32k, AC = $38k.
- SV = −$8k and SPI = 0.80: behind schedule.
- CV = −$6k and CPI = 0.84: over budget.
- EAC = 100 ÷ 0.842 ≈ **$118.8k**.

Most DMAIC projects are tracked by milestones, but EVM is useful for large improvement programmes and DFSS projects with significant budgets.

<!-- ---------------------------------------------------------- M&P tools -->
::: node affinity_diagram
name: Affinity Diagram
type: Tool
summary: A tool for organizing large numbers of ideas, opinions or VOC verbatims into natural groups by silently sorting cards by similarity and then naming each group with a header. It is also called the KJ method, after Jiro Kawakita.
aliases: KJ method, affinity chart, affinity grouping
part_of: topic_mp_tools
phase: Define, Analyze, Improve
is_a: seven_mp_tools
related: voice_of_customer, brainstorming, interrelationship_digraph
bok: ASQ CSSBB IV.D
:::
### Steps
1. State the issue ("What do customers say about our invoicing?").
2. Write each idea or verbatim on a separate card or sticky note.
3. **Silently** sort the cards into groups that "feel" related. Anyone may move any card; do not discuss yet.
4. When sorting stabilizes, discuss and create a **header card** for each group that captures its essence.
5. Optionally, group the groups into super-groups, and draw relationships.

### Example (40 VOC comments → 5 themes)
Accuracy of prices and quantities (14 comments) · PO number missing or wrong (9) · Hard-to-read layout (7) · Late invoices (6) · Difficult dispute process (4). The themes then become needs in the [[ctq_tree]], and the counts feed a [[pareto_chart]].

**Why silent sorting:** it avoids debates over individual cards and lets patterns emerge bottom-up instead of being forced into preconceived categories.

::: node interrelationship_digraph
name: Interrelationship Digraph
type: Tool
summary: A diagram that maps cause-and-effect relationships among several complex, intertwined issues by drawing arrows between them. Issues with the most outgoing arrows are key drivers (root causes); those with the most incoming arrows are key outcomes.
aliases: Relations diagram, ID, interrelationship diagram
part_of: topic_mp_tools
phase: Analyze
is_a: seven_mp_tools
related: affinity_diagram, cause_effect_diagram, systems_thinking
bok: ASQ CSSBB IV.D
:::
### Steps
1. Place the issues (often affinity headers) in a circle.
2. For each pair, ask "does A cause or influence B, or vice versa?" Draw **one** arrow in the dominant direction, or none.
3. Count the arrows **out** and **in** for each issue.
4. **Drivers** have the most outgoing arrows (focus improvement here). **Outcomes** have the most incoming arrows (good indicators to measure).

### Example: late deliveries
| Issue | Out | In | Role |
|---|---|---|---|
| Inaccurate demand forecast | 4 | 0 | **Key driver** |
| Frequent schedule changes | 3 | 1 | Driver |
| Long changeovers | 2 | 1 | |
| Material shortages | 1 | 3 | |
| Overtime and expediting | 0 | 3 | |
| Late deliveries | 0 | 5 | **Key outcome** |

::: node tree_diagram
name: Tree Diagram
type: Tool
summary: A diagram that systematically breaks a broad goal, need or problem into successively more detailed levels (means, sub-means, tasks or causes) until actionable items are reached. CTQ trees, WBS and fault trees are special cases.
aliases: Systematic diagram, hierarchy diagram, tree chart
part_of: topic_mp_tools
phase: Define, Improve
is_a: seven_mp_tools
related: ctq_tree, work_breakdown_structure, fault_tree_analysis, five_whys
bok: ASQ CSSBB IV.D
:::
**Uses:** turning a goal into actions ("How?" at each level), breaking a need into CTQs ([[ctq_tree]]), decomposing project work ([[work_breakdown_structure]]), drilling into causes ("Why?") as in a [[five_whys]] tree or a [[fault_tree_analysis|fault tree]].

**Check each level:** are the children necessary and sufficient to achieve the parent? Ask "how?" moving right and "why?" moving left.

::: node prioritization_matrix
name: Prioritization Matrix
type: Tool
summary: A matrix that ranks options (projects, causes, solutions) against weighted criteria. Weights may come from consensus or from pairwise comparisons, as in the full analytical criteria method or AHP.
aliases: Criteria matrix, weighted decision matrix, full analytical criteria method, AHP
part_of: topic_mp_tools
phase: Define, Improve
is_a: seven_mp_tools
related: criteria_selection_matrix, project_prioritization_matrix, pugh_matrix, multivoting
bok: ASQ CSSBB IV.D
:::
### Three approaches
1. **Full analytical criteria method:** compare the criteria pairwise to derive weights (similar to the Analytic Hierarchy Process), then compare the options pairwise under each criterion. Rigorous but slow.
2. **Consensus criteria method:** the team agrees weights (for example by distributing 100 points), then ranks or scores the options per criterion. The weighted sum gives the priority.
3. **Combination ID/matrix method:** combines an interrelationship digraph with a matrix to find drivers.

### Example (consensus method): choosing a solution for invoice errors
| Option | Effectiveness (0.4) | Cost (0.2) | Speed to implement (0.2) | Risk (0.2) | Score |
|---|---|---|---|---|---|
| PO-matching validation in ERP | 5 | 3 | 2 | 4 | 3.8 |
| Mistake-proofed order form | 4 | 5 | 5 | 5 | **4.6** |
| Extra review step | 2 | 3 | 5 | 4 | 3.2 |

The mistake-proofed form ranks first. Note that the "extra review" (inspection) option scores lowest, as expected.

::: node matrix_diagram
name: Matrix Diagram
type: Tool
summary: A diagram showing the presence and strength of relationships between two or more sets of items. Its forms are L (2 sets), T (3 sets, 2 related to a common one), Y (3 sets, each related to the other two), X (4 sets), C (3 sets simultaneously) and roof-shaped (a set with itself).
aliases: Relationship matrix, L-shaped matrix, T-shaped matrix, X-shaped matrix
part_of: topic_mp_tools
phase: Define, Measure, Analyze
is_a: seven_mp_tools
related: qfd, cause_effect_matrix, raci_matrix, x_matrix
bok: ASQ CSSBB IV.D
:::
| Shape | Sets related | Typical use |
|---|---|---|
| **L** | A ↔ B | Customer requirements vs product features; responsibilities ([[raci_matrix|RACI]]) |
| **T** | A ↔ B and A ↔ C | Product defects vs causes and vs departments |
| **Y** | A ↔ B, B ↔ C, C ↔ A | Requirements, functions and parts, all pairwise |
| **X** | Four sets in a cycle | Hoshin [[x_matrix]] |
| **C** | A, B, C simultaneously (3-D) | Rare; complex interactions |
| **Roof** | A ↔ A | Correlations among technical requirements in a [[qfd|House of Quality]] |

**Symbols:** ◎ strong (9), ○ medium (3), △ weak (1). With weights, a matrix becomes a [[prioritization_matrix]] or a [[cause_effect_matrix]].

::: node pdpc
name: Process Decision Program Chart (PDPC)
type: Tool
summary: A contingency-planning tree that lays out the steps of a plan, asks what could go wrong at each step, and lists countermeasures, marking each as feasible (O) or impractical (X). It is used to risk-proof implementation plans.
aliases: PDPC, process decision program chart, contingency chart
part_of: topic_mp_tools
phase: Improve
is_a: seven_mp_tools
related: implementation_plan, fmea, project_risk_management, risk_analysis_mitigation
bok: ASQ CSSBB IV.D
:::
### Steps
1. Develop a tree of the plan (objective → main activities → tasks).
2. For each task, brainstorm **what could go wrong**.
3. For each problem, list **countermeasures**.
4. Mark the countermeasures **O** (feasible) or **X** (impractical), and add the feasible ones to the plan.

### Example: roll out new SMED changeover standard on 3 shifts
- **Task:** train operators. *Could go wrong:* night shift unavailable for daytime training → *countermeasure:* train on shift with a trainer on nights (O); pay overtime for a daytime session (X: budget).
- **Task:** pre-stage the tools. *Could go wrong:* tool cart missing items → *countermeasure:* shadow-board cart with a checklist (O).
- **Task:** go live. *Could go wrong:* first changeovers take longer → *countermeasure:* the BB and the process owner on the floor for the first week; temporary extra buffer of parts (O).

PDPC is lighter than an FMEA and well suited to plans and schedules rather than product or process designs.

::: node activity_network_diagram
name: Activity Network Diagram
type: Tool
summary: A network diagram showing the sequence and dependencies of project activities and their durations, used to calculate the critical path and schedule. It is also called an arrow diagram (activity-on-arrow) or a precedence diagram (activity-on-node).
aliases: Arrow diagram, AOA, AON, precedence diagram, network diagram
part_of: topic_mp_tools
phase: Define, Improve
is_a: seven_mp_tools
feeds: critical_path_method, pert
related: gantt_chart
bok: ASQ CSSBB IV.D
:::
- **Activity-on-node (AON / precedence diagram):** boxes are activities, arrows are dependencies. This is the most common form today.
- **Activity-on-arrow (AOA / arrow diagram):** arrows are activities, nodes are events. It sometimes needs dummy activities.
- **Dependency types:** finish-to-start (most common), start-to-start, finish-to-finish, start-to-finish, with optional lags.

The diagram is the input for the forward and backward passes of [[critical_path_method|CPM]] and for [[pert|PERT]] probability calculations.
