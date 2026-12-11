<!-- domain: deployment -->
# Enterprise-Wide Deployment & Leadership

<!-- ------------------------------------------------ org considerations -->
::: node business_systems_processes
name: Business Systems & Processes
type: Concept
summary: How an organization's business systems (end-to-end value chains such as order-to-cash or procure-to-pay) are composed of cross-functional processes, and why improvement projects must be scoped with these interdependencies in mind.
aliases: Business system, value chain, end-to-end process, Porter value chain
part_of: topic_org_considerations
related: process_hierarchy, process, sipoc, systems_thinking
bok: ASQ CSSBB I.A.3
:::
### Definitions
- **Business system:** a set of interrelated processes that together deliver an organizational outcome. Examples: *order-to-cash*, *procure-to-pay*, *hire-to-retire*, *idea-to-launch*, *record-to-report*.
- **Process:** a set of activities that turns inputs into outputs ([[process]]). Processes cut **horizontally** across the vertical functional silos (sales, operations, finance).
- **Porter's value chain (1985):** *primary activities* (inbound logistics, operations, outbound logistics, marketing and sales, service) supported by *support activities* (firm infrastructure, HR, technology development, procurement).

### Why it matters to a Black Belt
- Problems often appear in one function but are caused in another. For example, invoice disputes (Finance) are often caused by wrong prices entered at order entry (Sales).
- Improving one process can shift problems elsewhere (suboptimization, see [[systems_thinking]]). Track [[project_metrics|consequential metrics]].
- Scope projects at the right level of the [[process_hierarchy]]. Use a [[sipoc]] to set boundaries, and a [[value_stream_map]] to see the whole system.

::: node process_hierarchy
name: Process Hierarchy (Levels)
type: Concept
summary: A layered decomposition of an organization's work: enterprise → business systems / value streams → processes → subprocesses → activities → tasks. It is used to scope projects and assign process ownership.
aliases: Process architecture, process levels, APQC PCF
part_of: topic_org_considerations
related: business_systems_processes, sipoc, tree_diagram, process_owner
:::
| Level | Example (manufacturer) | Typical tool |
|---|---|---|
| 0 Enterprise | Value chain of the company | Value chain, strategy map |
| 1 Business system / value stream | Order-to-cash | Enterprise SIPOC, high-level VSM |
| 2 Process | Order fulfilment | SIPOC, VSM |
| 3 Subprocess | Pick–pack–ship | Swimlane map |
| 4 Activity | Pick items for an order | Detailed flowchart, time study |
| 5 Task | Scan location barcode | Work instruction, standard work |

- A **DMAIC project** is usually scoped at level 2–3. A level-1 problem ("improve order-to-cash") is a programme of several projects. A level-5 fix is a just-do-it.
- Standard taxonomies exist, for example the **APQC Process Classification Framework**, which helps when benchmarking.
- Each level-1 or level-2 process should have a named [[process_owner]].

::: node lss_deployment_model
name: Lean Six Sigma Deployment Model
type: Concept
summary: How an organization launches and institutionalizes Lean Six Sigma: leadership commitment, governance, selection and training of belts in waves linked to real projects, project pipeline, finance validation, communication, recognition and integration into the management system.
aliases: Six Sigma deployment, deployment plan, deployment infrastructure
part_of: topic_org_considerations
related: belt_system, deployment_success_factors, project_pipeline, lss_steering_committee
:::
### Building blocks
1. **Leadership and governance:** [[executive_leadership]], a [[lss_steering_committee|steering committee]], a deployment champion.
2. **Infrastructure:** [[master_black_belt|MBBs]], full-time [[black_belt|BBs]], part-time [[green_belt|GBs]], [[finance_partner|Finance partners]], a project tracking database, statistical software.
3. **Training in waves, tied to projects:** Black Belt training is often about four weeks of classroom spread over about four months. Each candidate works a real project between sessions ("learn → apply → review"). Training without a project is called "belt tourism".
4. **Project pipeline:** projects derived from strategy and selected with criteria ([[project_pipeline]], [[project_selection_criteria]]).
5. **Results and rewards:** benefits validated by Finance ([[benefits_validation]]), recognition, and BB roles used as a leadership development path.
6. **Communication and change management:** a deployment-level [[communication_plan]], success stories, a [[change_management]] plan.
7. **Integration:** LSS gradually becomes "how we work", embedded in strategy deployment ([[hoshin_kanri]]), daily management and the QMS ([[iso_9001]]).

### Rules of thumb often cited (from large deployments such as GE's)
- About **1 Black Belt per 100 employees** and **1 MBB per 10–15 BBs**. Green Belts are several times the number of BBs.
- Choose high-potential people as Black Belts. A full-time role of about two years, followed by promotion, makes the role attractive.

### Deployment phases
**Launch** (leaders trained, first wave of projects) → **expand** (more waves, more functions, internal MBBs) → **institutionalize** (self-sustaining, belts in line roles, LSS in performance management).

::: node deployment_success_factors
name: Deployment Success Factors & Failure Modes
type: Concept
summary: What makes Lean Six Sigma deployments succeed (visible leadership, strategic projects, top talent, Finance-validated results, sustained Control) and why they often fail (flavour-of-the-month, poor project selection, training without projects, bureaucracy, layoffs).
aliases: Why Six Sigma fails, critical success factors
part_of: topic_org_considerations
related: lss_deployment_model, organizational_roadblocks, case_home_depot_six_sigma, case_3m_six_sigma_innovation
:::
| Success factor | Corresponding failure mode |
|---|---|
| CEO and leaders visibly lead, review and ask the right questions | Delegated to the quality department; "flavour of the month" |
| Projects derived from strategy and customer pain | Pet projects, too big, or no measurable Y |
| Best people chosen as BBs; career path afterwards | Poor performers "released" into belt roles |
| Real projects in training; coaching by MBBs | "Belt mills": certificates without results |
| Finance validates benefits; honest accounting | Inflated or double-counted savings, loss of credibility |
| Control phase taken seriously; process owners own results | Gains evaporate after the team disbands |
| Method fitted to the problem (kaizen, DMAIC, DFSS) | Every problem forced through 5 months of DMAIC |
| Respect for people; improvements free capacity for growth | LSS seen as a headcount-reduction tool, so people stop contributing ideas |
| Balance between efficiency and innovation | Over-applied to R&D, which stifles creativity (see [[case_3m_six_sigma_innovation]]) |

::: node strategic_planning
name: Strategic Planning
type: Concept
summary: The process by which an organization defines its mission, vision and long-term objectives, analyzes its environment, and chooses the strategies and initiatives (including improvement projects) to achieve them.
aliases: Strategy, strategic plan
part_of: topic_strategic_deployment
uses: swot_analysis, pestle_analysis
precedes: hoshin_kanri
related: balanced_scorecard, okrs
bok: ASQ CSSBB I.A.4
:::
### Typical cycle
1. **Mission** (why we exist), **vision** (where we want to be), **values**.
2. **Environmental scan:** external ([[pestle_analysis|PESTLE]], competitors, customers) and internal (capabilities, performance, [[benchmarking]]). Summarize in a [[swot_analysis|SWOT]].
3. **Strategic objectives:** 3–5-year breakthrough goals.
4. **Annual objectives and KPIs:** a [[balanced_scorecard]] or [[okrs|OKRs]].
5. **Deployment:** cascade through [[hoshin_kanri]] and an [[x_matrix]] down to improvement projects and daily work.
6. **Review:** monthly reviews (PDCA) and an annual reflection.

### Link to Lean Six Sigma
Six Sigma projects are a main execution vehicle for strategic objectives that need process improvement. Project selection should be traceable to the strategy. A good test: "which strategic objective and KPI does this charter move?"

::: node hoshin_kanri
name: Hoshin Kanri (Policy Deployment)
type: Methodology
summary: A Japanese strategic planning and execution system that aligns the whole organization on a few breakthrough objectives, deploys them level by level through catchball, and reviews progress with PDCA.
aliases: Policy deployment, strategy deployment, hoshin planning, Hoshin
part_of: topic_strategic_deployment
uses: catchball, x_matrix, pdca
related: strategic_planning, balanced_scorecard, okrs
bok: ASQ CSSBB I.A.4
:::
### Meaning
*Hoshin* ≈ "direction / compass needle", *kanri* ≈ "management / control". It is "managing the direction". It developed in Japan in the 1960s as part of TQC, and Western companies adopted it in the 1980s–90s.

### The system
1. **Breakthrough objectives (3–5 years):** a few vital changes, not everything.
2. **Annual objectives:** this year's steps toward the breakthroughs.
3. **Deployment:** each level defines its own targets and *means* (improvement priorities and projects) through **[[catchball]]**.
4. **Implementation:** projects ([[dmaic|DMAIC]], [[kaizen_event|kaizen]]) and daily management.
5. **Monthly review:** a "bowling chart" showing each metric's monthly target vs actual in green/red; countermeasures for the red cells.
6. **Annual reflection ([[hansei]])** feeds the next year's plan.

### Distinguishing features
- **Vital few:** typically 3–5 breakthrough objectives, which forces trade-offs.
- **Means and ends together:** every target comes with the improvement means that will achieve it (Deming's "goals with methods").
- **Two-way, not top-down:** catchball makes the plan feasible and creates buy-in.
- **One-page tools:** the [[x_matrix]] and A3 plans.

::: node catchball
name: Catchball
type: Concept
summary: The iterative, two-way dialogue in hoshin kanri in which objectives and means are passed ("thrown") between management levels until targets are realistic, understood and owned by those who must deliver them.
aliases: Catch-ball
part_of: topic_strategic_deployment
related: hoshin_kanri, nemawashi
:::
**How it works:** senior management proposes an objective. The next level replies with what is feasible, which resources are needed and which means they propose. The objective and means are refined and passed back. This repeats down the organization.

**Why it matters:** it replaces "management by decree" with commitment, surfaces resource conflicts early, and links every project to strategy. It is similar in spirit to [[nemawashi]] (consensus building before decisions).

::: node x_matrix
name: X-Matrix
type: Tool
summary: A one-page hoshin kanri tool that links 3–5-year breakthrough objectives, annual objectives, top-level improvement priorities (projects) and measurable targets through correlation matrices, and assigns owners.
aliases: Hoshin X-matrix, X matrix, strategy deployment matrix
part_of: topic_strategic_deployment
uses: matrix_diagram
related: hoshin_kanri, project_selection_criteria
:::
### Layout (read clockwise from the bottom)
| Position | Content |
|---|---|
| **South** | Breakthrough objectives (3–5 years) |
| **West** | Annual objectives |
| **North** | Top-level improvement priorities (projects and initiatives) |
| **East** | Targets to improve (KPIs with numbers) |
| **Far east (right side)** | Resources / owners for each priority |
| **Corners** | Correlation matrices (strong/weak/none) between adjacent lists |

### Example (abbreviated)
- *Breakthrough:* "Be the on-time-delivery leader in our segment."
- *Annual:* "OTD from 82% to 95%."
- *Priority:* "DMAIC project: reduce order-entry errors" and "Kaizen: SMED on press line 3."
- *Target:* "Order-entry error DPMO < 2,000", "changeover < 20 min".
- *Owner:* Black Belt J. Ortiz; process owner M. Chen.

Every project in the pipeline should trace to a correlation dot on the X-matrix. Projects with no dot are candidates to stop.

::: node swot_analysis
name: SWOT Analysis
type: Tool
summary: A strategic planning tool that lists internal Strengths and Weaknesses and external Opportunities and Threats, often extended into a TOWS matrix of strategy options.
aliases: SWOT, TOWS matrix
part_of: topic_strategic_deployment
feeds: strategic_planning
related: pestle_analysis
:::
| | Helpful | Harmful |
|---|---|---|
| **Internal** | Strengths | Weaknesses |
| **External** | Opportunities | Threats |

**TOWS strategies:** SO (use strengths to seize opportunities) · WO (fix weaknesses to seize opportunities) · ST (use strengths to counter threats) · WT (defensive moves).

**Example (regional hospital):** S = strong cardiology reputation; W = long ED waiting times (a good DMAIC target); O = ageing population, so more demand; T = new competing private clinic. One WO strategy: an LSS programme on ED flow to capture demand ([[project_ed_wait_time]]).

**Pitfalls:** vague bullet lists without evidence; mixing internal and external factors; no follow-through into actions.

::: node pestle_analysis
name: PESTLE Analysis
type: Tool
summary: A scan of the external macro-environment across Political, Economic, Social, Technological, Legal and Environmental factors that may affect the organization's strategy.
aliases: PEST, PESTEL, PESTLE
part_of: topic_strategic_deployment
feeds: swot_analysis
:::
| Factor | Example questions |
|---|---|
| Political | Trade policy, tariffs, government stability, public funding |
| Economic | Growth, inflation, interest and exchange rates, labour costs |
| Social | Demographics, customer expectations, skills availability |
| Technological | Automation, AI, digital channels, new materials |
| Legal | Product liability, data privacy, safety and quality regulation |
| Environmental | Emissions rules, energy costs, circular economy, climate risk |

The PESTLE output feeds the Opportunities/Threats half of the [[swot_analysis|SWOT]].

::: node okrs
name: OKRs (Objectives and Key Results)
type: Tool
summary: A goal-setting framework in which qualitative, ambitious Objectives are paired with a few measurable Key Results, set and reviewed frequently (often quarterly). It originated at Intel and was popularized by Google.
aliases: OKR, objectives and key results
part_of: topic_strategic_deployment
related: hoshin_kanri, kpi, balanced_scorecard
:::
- **Objective:** what we want to achieve, for example "Make ordering effortless for our customers".
- **Key results:** how we will know, 2–5 measurable outcomes, for example "Order-entry errors from 3.1% to 0.5%" and "Average order time from 9 to 4 minutes".
- Andy Grove used them at Intel in the 1970s; John Doerr brought them to Google in 1999 (*Measure What Matters*, 2018).

**Relation to LSS:** key results are natural Big Ys for projects. Unlike hoshin kanri, OKRs do not require the *means* to be specified. Pair each KR with a method (project, kaizen) to avoid Deming's "targets without methods".

<!-- ------------------------------------------------- project selection -->
::: node project_identification
name: Project Identification (Sources of Projects)
type: Concept
summary: Where Lean Six Sigma projects come from: the voices of the customer, business, process and employee; cost of poor quality; strategic gaps; benchmarking; audits; risk analyses; and value stream future-state plans.
aliases: Project sources, finding projects, voice of the business
part_of: topic_project_selection
precedes: project_selection_criteria
related: voice_of_customer, voice_of_business, copq, value_stream_map
:::
| Source | Examples |
|---|---|
| **Voice of the customer** | Complaints, returns, warranty claims, NPS detractor comments, lost orders |
| **Voice of the business** | Strategic objectives ([[x_matrix]]), budget gaps, [[copq|COPQ]], margin erosion |
| **Voice of the process** | Out-of-control signals, low [[cpk|Cpk]], high scrap, long [[lead_time|lead time]], bottlenecks |
| **Voice of the employee** | Suggestions, frustrations, safety observations |
| **Benchmarking** | Gaps against competitors or best-in-class ([[benchmarking]]) |
| **Risk and compliance** | High-[[rpn|RPN]]/AP items in [[fmea|FMEAs]], audit nonconformities, regulatory changes |
| **Lean assessments** | [[value_stream_map|Future-state VSM]] kaizen bursts |

**Top-down** (strategy → Big Y → project Ys) gives alignment. **Bottom-up** (gemba problems) gives engagement and quick wins. Healthy pipelines use both.

::: node project_selection_criteria
name: Project Selection Criteria
type: Concept
summary: The tests a candidate project should pass: strategic alignment, customer and financial impact, a measurable Y, an unknown root cause, available data, appropriate scope and duration, sponsor support, and acceptable risk and resources.
aliases: Good project characteristics, project screening
part_of: topic_project_selection
uses: project_prioritization_matrix, pareto_priority_index
related: choosing_a_methodology, project_charter
bok: ASQ CSSBB I.A.4 · IASSC 1.3
:::
### A good DMAIC project...
1. is **linked to strategy** or a key customer CTQ;
2. has a **measurable Y** with a baseline, or data that can be collected quickly;
3. has a **meaningful benefit** (financial, customer, safety, compliance);
4. has an **unknown root cause**, since otherwise it is a just-do-it;
5. has a **manageable scope**: one main Y, one process, about 3–6 months;
6. has a **committed sponsor and process owner**;
7. has **resources available** (team time, data access);
8. has **acceptable risk** and no conflict with other initiatives.

### Red flags
"Implement system X" (the solution is in the title) · "improve communication" (no measurable Y) · "fix everything in the plant" (too big) · no process owner · data impossible to obtain · politically driven with no sponsor.

::: node project_prioritization_matrix
name: Project Prioritization Matrix
type: Tool
summary: A weighted scoring matrix that rates candidate projects against agreed criteria (impact, alignment, effort, risk, time) to produce a ranked list for the project pipeline.
aliases: Project selection matrix, project scoring matrix
part_of: topic_project_selection
is_a: prioritization_matrix
related: pareto_priority_index, project_pipeline
phase: Define
:::
### How to build it
1. Agree the criteria and their weights with the steering committee (weights summing to 100% or 10).
2. Score each project on each criterion (for example 1/3/9, or 1–5). For "cost" or "risk", score so that **higher = better** (low effort scores high).
3. Weighted score = Σ(weight × score). Rank the projects.
4. Sanity-check the result, balance the portfolio, then decide.

### Example
| Criterion (weight) | A: invoice errors | B: press changeover | C: new ERP module |
|---|---|---|---|
| Strategic alignment (0.30) | 9 | 3 | 9 |
| Financial benefit (0.25) | 3 | 9 | 9 |
| Customer impact (0.20) | 9 | 3 | 3 |
| Ease / low effort (0.15) | 3 | 9 | 1 |
| Time to benefit (0.10) | 9 | 9 | 1 |
| **Weighted total** | **6.6** | **6.0** | **5.8** |

A ranks first (2.7 + 0.75 + 1.8 + 0.45 + 0.9 = 6.6). C's high benefit is offset by its effort and time; it is also more of an IT implementation than a DMAIC project.

::: node pareto_priority_index
name: Pareto Priority Index (PPI)
type: Metric
summary: A project ranking metric: PPI = (Savings × Probability of success) ÷ (Cost × Time to completion in years). Higher values indicate better projects; values above 1 are usually worth pursuing.
aliases: PPI
part_of: topic_project_selection
related: project_prioritization_matrix, roi, npv
phase: Define
:::
```formula
PPI = (Savings × P(success)) / (Cost × Time to completion [years])
```

### Example
| Project | Savings | P(success) | Cost | Time (yr) | PPI |
|---|---|---|---|---|---|
| A: reduce scrap on line 2 | $200,000 | 0.8 | $50,000 | 0.5 | (200,000 × 0.8) / (50,000 × 0.5) = **6.4** |
| B: redesign warranty process | $500,000 | 0.5 | $100,000 | 1.0 | (500,000 × 0.5) / (100,000 × 1.0) = **2.5** |
| C: automate data collection | $60,000 | 0.9 | $40,000 | 1.5 | (60,000 × 0.9) / (40,000 × 1.5) = **0.9** |

A ranks first and B second. C is below 1 and probably not worth doing as specified.

**Notes:** PPI ignores the time value of money ([[npv|NPV]] is better for long projects). P(success) is a subjective estimate. It is useful for comparing projects of similar type.

::: node project_pipeline
name: Project Pipeline (Portfolio)
type: Concept
summary: The managed flow of improvement opportunities from idea bank through screening, chartering and execution to closure, sized to the deployment's capacity and balanced between quick wins and strategic projects.
aliases: Project portfolio, project funnel, idea bank
part_of: topic_project_selection
related: project_identification, project_selection_criteria, lss_steering_committee
:::
**Stages:** idea bank → screening (criteria) → prioritization ([[project_prioritization_matrix|matrix]]/[[pareto_priority_index|PPI]]) → charter approved → active (DMAIC tollgates) → completed / closed → benefits tracked.

**Management practices**
- Review it monthly in the steering committee. Keep **WIP limits** on active projects per belt: too many projects in parallel slows them all down, which is Little's Law applied to projects.
- Keep enough "ready-to-launch" chartered projects that belts never wait.
- Balance the portfolio: quick wins (credibility), strategic projects (impact) and capability-building projects (learning).
- Kill or re-scope stalled projects explicitly.

<!-- -------------------------------------------------------------- roles -->
::: node belt_system
name: The Belt System
type: Concept
summary: The martial-arts-inspired hierarchy of Lean Six Sigma roles (White, Yellow, Green, Black and Master Black Belt) that defines training depth, time commitment and responsibility within a deployment.
aliases: Belts, belt levels, belt hierarchy
part_of: topic_roles
developed_by: person_mikel_harry, org_motorola
related: iso_18404, lss_deployment_model
:::
| Role | Typical training | Time on LSS | Main responsibilities |
|---|---|---|---|
| [[white_belt|White Belt]] | Hours (awareness) | Occasional | Understand concepts, support projects |
| [[yellow_belt|Yellow Belt]] | 1–3 days | Part-time | Team member, data collection, small improvements |
| [[green_belt|Green Belt]] | ~1–2 weeks (~80 h) + project | 20–50% | Leads smaller projects in own area; supports BB projects |
| [[black_belt|Black Belt]] | ~4 weeks (~160 h) over ~4 months + projects | Usually 100% | Leads complex cross-functional projects; coaches GBs |
| [[master_black_belt|Master Black Belt]] | BB + advanced statistics, coaching, deployment | 100% | Trains and mentors belts, advises leadership, owns methodology |

Supporting roles that are not "belts" include [[executive_leadership|executives]], [[champion|champions]], [[project_sponsor|sponsors]], [[process_owner|process owners]] and [[finance_partner|Finance]]. Training lengths vary widely between organizations. [[iso_18404|ISO 18404]] defines the expected competencies.

::: node executive_leadership
name: Executive Leadership
type: Role
summary: Top management's role in a Lean Six Sigma deployment: set the vision and strategy, choose and resource the vital few projects, assign the best people, remove barriers, review results and model data-driven behaviour.
aliases: Senior leadership, top management, CEO role
part_of: topic_roles
related: lss_steering_committee, deployment_success_factors, deming_14_points
bok: ASQ CSSBB I.B.1
:::
**Responsibilities:** create a case for change and constancy of purpose; link LSS to strategy ([[hoshin_kanri]]); approve the deployment plan and budget; release top talent as belts; attend tollgate and project reviews; integrate LSS into performance management and promotion; communicate successes; protect the effort through economic cycles.

**Real example:** at GE, Jack Welch made Six Sigma part of how executives were evaluated and rewarded, with a significant share of senior managers' bonuses reportedly tied to it. This sent an unmistakable signal ([[case_ge_six_sigma]]).

**Behaviours that kill deployments:** delegating LSS to a staff function, asking "how many people trained?" instead of "what did we learn and gain?", using projects to justify headcount cuts.

::: node lss_steering_committee
name: Steering Committee (Quality Council)
type: Role
summary: The senior governance body that sets direction for the deployment, selects and prioritizes projects, allocates resources, resolves cross-functional issues and reviews progress and results.
aliases: Quality council, LSS council, deployment council
part_of: topic_roles
related: executive_leadership, project_pipeline, champion
:::
Juran's "quality council" is its ancestor. Typical members are business-unit leaders, the deployment champion, an MBB and Finance. It meets monthly to review the pipeline and active projects, approve charters and closures, and remove cross-functional barriers.

::: node champion
name: Champion
type: Role
summary: A senior manager who sponsors Lean Six Sigma in a business area. Champions select and scope projects, secure resources, remove organizational barriers, and review projects at tollgates.
aliases: Deployment champion, project champion, business champion
part_of: topic_roles
related: project_sponsor, executive_leadership, tollgate_review
bok: ASQ CSSBB I.B.1 · IASSC 1.1
:::
- **Deployment champion:** owns the whole LSS deployment or a business unit's deployment: plan, pipeline, belts, results.
- **Project champion:** removes barriers for specific projects, holds tollgate reviews, and keeps the project aligned with business needs. In many organizations this is the same person as the [[project_sponsor|sponsor]].

**Key skills:** asking for data and evidence; coaching rather than solving; clearing cross-functional politics; holding the line on scope.

::: node project_sponsor
name: Project Sponsor
type: Role
summary: The manager who owns the business problem and its results. The sponsor approves the charter, provides resources and authority, attends tollgates and is accountable for realizing and sustaining the benefits.
aliases: Sponsor, project owner
part_of: topic_roles
related: champion, process_owner, project_charter
:::
The sponsor is usually the leader of the function where the Y "lives", often the process owner's manager. A project without an engaged sponsor rarely survives the Improve phase, because implementing changes needs authority.

::: node process_owner
name: Process Owner
type: Role
summary: The person accountable for the end-to-end performance of a process. Process owners provide knowledge and team members during the project and take over the improved process, its control plan and its metrics at handoff.
aliases: Process owner role
part_of: topic_roles
related: process_owner_handoff, control_plan, process_hierarchy
bok: ASQ CSSBB I.B.1
:::
**During the project:** a team member or key stakeholder; validates the process map and data; co-designs the solutions.

**At and after Control:** signs the [[control_plan]], owns the [[response_plan]], monitors the control charts, and reports the sustained results ([[process_owner_handoff]]).

**Real-world issue:** cross-functional processes often have no owner, only owners of the functional pieces. Appointing end-to-end process owners is a common deployment step.

::: node master_black_belt
name: Master Black Belt (MBB)
type: Role
summary: The most senior Lean Six Sigma practitioner: an expert in statistics and methods who trains and mentors Black and Green Belts, reviews projects, advises leadership on deployment and project selection, and owns methodological standards.
aliases: MBB
part_of: topic_roles
related: black_belt, belt_system
:::
**Typical profile:** several years as a successful BB, a portfolio of completed projects, advanced statistical knowledge (DOE, regression, reliability), teaching and coaching skills, and business acumen.

**Activities:** delivering training; coaching projects through tollgates; reviewing statistical work; certifying belts; maintaining training materials and the toolkit; helping executives build the [[project_pipeline]].

::: node black_belt
name: Black Belt (BB)
type: Role
summary: A full-time improvement leader trained in DMAIC, statistics, Lean and change management, who leads complex cross-functional projects, coaches Green Belts and drives measurable business results.
aliases: BB, Six Sigma Black Belt
part_of: topic_roles
related: master_black_belt, green_belt, cert_asq_cssbb, cert_iassc_icbb
bok: ASQ CSSBB I.B.1
:::
### Responsibilities
Lead several projects a year (often 3–6, depending on size); apply the full toolkit; facilitate teams; manage stakeholders; report to champions; coach Green Belts; transfer knowledge to process owners; document projects for replication.

### Competencies
Statistics (inference, regression, DOE, SPC, MSA, capability) · Lean (VSM, flow, pull, SMED) · project management · facilitation and change leadership · business and financial acumen · communication with executives.

### Career path
Many companies use the BB role as a two-to-three-year leadership development assignment, after which BBs move into line management.

::: node green_belt
name: Green Belt (GB)
type: Role
summary: A part-time practitioner who leads smaller DMAIC projects within their own function, or supports Black Belt projects, using the core Lean Six Sigma tools and basic statistics.
aliases: GB
part_of: topic_roles
related: black_belt, yellow_belt
:::
Green Belts typically spend 20–50% of their time on improvement. Because they work in the process every day, they bring deep process knowledge and implement changes credibly. Black Belts coach them on the analysis.

::: node yellow_belt
name: Yellow Belt (YB)
type: Role
summary: An employee with basic Lean Six Sigma training who participates as a team member, helps collect data and map processes, and leads small local improvements.
aliases: YB
part_of: topic_roles
related: green_belt, white_belt
:::
Typical training: 1–3 days covering DMAIC overview, process mapping, the basic tools, waste and 5S.

::: node white_belt
name: White Belt
type: Role
summary: An employee with awareness-level training in Lean Six Sigma concepts and vocabulary, enough to support projects and the improvement culture.
aliases: White belt
part_of: topic_roles
related: yellow_belt
:::
Usually a few hours of awareness training: what LSS is, why the organization uses it, the eight wastes, and how to contribute ideas.

::: node finance_partner
name: Finance Partner
type: Role
summary: The Finance representative who helps define the project's financial baseline and benefit categories, validates savings at closure, and tracks realized benefits over time, which keeps the deployment financially credible.
aliases: Finance representative, financial analyst, finance champion
part_of: topic_roles
related: benefits_validation, hard_vs_soft_savings, business_case
:::
**At Define:** agree how benefits will be calculated and which category they fall into ([[hard_vs_soft_savings]]).
**At Control:** validate the actual results against the baseline ([[benefits_validation]]).
**After closure:** track realization, typically for 12 months.

<!-- ------------------------------------------------- change management -->
::: node change_management
name: Change Management
type: Concept
summary: The structured approach to moving individuals, teams and organizations from the current state to a desired future state, addressing the human side of change (awareness, motivation, skills, reinforcement) so that technical improvements are adopted and sustained.
aliases: Organizational change, leading change, managing change
part_of: topic_change_management
uses: stakeholder_analysis, communication_plan, kotter_8_steps, lewin_change_model, adkar_model
related: resistance_to_change, ge_cap_qxa
bok: ASQ CSSBB I.B.2
:::
### Why it matters in LSS
A good statistical solution that operators bypass delivers nothing. GE summarized this as **E = Q × A**: effectiveness = quality of the solution × acceptance ([[ge_cap_qxa]]).

### Elements of a change plan
1. **Case for change:** data-based dissatisfaction with the current state (baseline, COPQ, customer pain).
2. **Vision:** a clear picture of the future state and "what's in it for me".
3. **Sponsorship:** visible leaders who model and reinforce the change.
4. **Stakeholder engagement:** [[stakeholder_analysis]] and involvement in the solution design.
5. **Communication:** a [[communication_plan]] that repeats the message through many channels.
6. **Capability:** training, coaching, job aids ([[training_plan]]).
7. **Reinforcement:** measures, recognition, standard work, leader routines ([[leader_standard_work]]).

### The change curve
People often move through shock → denial → frustration/resistance → exploration → acceptance → commitment, adapted from Kübler-Ross. Leaders should expect a dip in performance and morale and support people through it.

### Models compared
| Model | Level | Best for |
|---|---|---|
| [[lewin_change_model|Lewin]] | Organization | A simple mental model (unfreeze–change–refreeze) |
| [[kotter_8_steps|Kotter]] | Organization | Large transformations led from the top |
| [[adkar_model|ADKAR]] | Individual | Diagnosing where individuals are stuck |
| [[ge_cap_qxa|GE CAP]] | Project | Embedding change tools in DMAIC projects |
| [[beckhard_harris_formula|Beckhard-Harris]] | Diagnostic | Testing whether conditions for change exist |

::: node organizational_roadblocks
name: Organizational Roadblocks
type: Concept
summary: Structural, cultural and resource barriers that block improvement, such as functional silos, misaligned metrics and rewards, blame culture, conflicting priorities, lack of data, and initiative fatigue. It includes strategies to overcome them.
aliases: Organizational barriers, roadblocks to change
part_of: topic_change_management
related: resistance_to_change, deployment_success_factors, systems_thinking
bok: ASQ CSSBB I.B.2
:::
| Roadblock | Symptom | Countermeasure |
|---|---|---|
| Functional silos | "Not my department"; handoff failures | End-to-end process owners, cross-functional teams, SIPOC/VSM |
| Misaligned metrics and incentives | Purchasing rewarded on unit price while the plant pays for scrap | Align KPIs to value-stream outcomes; balanced scorecard |
| Blame culture / fear | Data hidden, problems not reported | Leaders respond to problems with "thank you" and help; Deming's point 8 |
| Conflicting priorities | Team members always pulled away | Steering-committee prioritization, protected time, WIP limits |
| Resource constraints | No time for projects | Full-time BBs, quick wins that free capacity |
| Poor data and IT systems | No reliable baseline | Manual data collection plans, quick MSA, IT on the steering committee |
| Initiative fatigue | "This too shall pass" | Integrate LSS into the existing management system; show early wins |
| Middle-management squeeze | Supervisors feel threatened | Involve them as champions and process owners; train them first |

::: node resistance_to_change
name: Resistance to Change
type: Concept
summary: The individual and group reactions that slow or block change, arising from fear, loss of control or status, habit, mistrust, or a poor understanding of the need. It is addressed through education, participation, support, negotiation and, only as a last resort, coercion.
aliases: Change resistance, overcoming resistance
part_of: topic_change_management
related: stakeholder_analysis, force_field_analysis, adkar_model, change_management
:::
### Why people resist
- **Technical:** habit, new skills required, fear of not being competent.
- **Political:** loss of power, status, budget or headcount.
- **Cultural:** clash with values ("we've always done it this way"), "not invented here".
- **Personal:** job security, uncertainty, extra workload, bad timing, mistrust of management, no clear "what's in it for me".

### Six approaches (Kotter & Schlesinger, HBR 1979)
| Approach | Use when | Drawback |
|---|---|---|
| Education & communication | Lack of information or inaccurate information | Time-consuming |
| Participation & involvement | Initiators lack information; resisters have power | Can be slow; may lead to poor design |
| Facilitation & support | Resistance comes from adjustment problems or fear | Time and expense |
| Negotiation & agreement | Someone clearly loses and has power | Can be expensive; invites others to negotiate |
| Manipulation & co-optation | Other tactics fail or are too expensive | Backfires if people feel manipulated |
| Explicit & implicit coercion | Speed is essential and initiators have power | Risky; leaves people angry |

### Practical tips for Black Belts
- Involve the people who do the work in mapping, data collection and solution design. People rarely resist what they helped create.
- Treat resistance as information: it often reveals real risks in the solution.
- Use data to depersonalize the problem ("the process" vs "you").

::: node lewin_change_model
name: Lewin's Change Model (Unfreeze-Change-Refreeze)
type: Concept
summary: Kurt Lewin's three-stage model: unfreeze the current state by creating readiness for change, move to the new state, then refreeze by embedding the new behaviours in structures and standards.
aliases: Unfreeze-change-refreeze, Lewin three-step model
part_of: topic_change_management
developed_by: person_lewin
related: force_field_analysis, kotter_8_steps
:::
| Stage | What happens | In DMAIC |
|---|---|---|
| **Unfreeze** | Create dissatisfaction and readiness; reduce restraining forces | Define/Measure: baseline data, COPQ, VOC make the need visible |
| **Change (move)** | Introduce new processes, behaviours, structures | Improve: pilot, implement, train |
| **Refreeze** | Stabilize: standards, rewards, controls | Control: SOPs, control plan, SPC, audits |

Lewin's **force-field theory** sees the current state as an equilibrium between driving and restraining forces. Change happens by strengthening drivers or, often more effectively, by **weakening restraints** ([[force_field_analysis]]).

::: node kotter_8_steps
name: Kotter's 8-Step Change Model
type: Concept
summary: John Kotter's eight steps for leading organizational change: create urgency, build a guiding coalition, form a vision, communicate it, empower action, generate short-term wins, consolidate gains, and anchor changes in the culture.
aliases: Kotter 8 steps, Leading Change
part_of: topic_change_management
developed_by: person_kotter
related: lewin_change_model, change_management
:::
1. **Establish a sense of urgency.** Use market and competitive realities and data, such as the cost of poor quality.
2. **Form a powerful guiding coalition** with enough power to lead the change.
3. **Create a vision and strategy.**
4. **Communicate the vision** constantly, and have the coalition model it.
5. **Empower broad-based action:** remove obstacles and change the systems and structures that undermine the vision.
6. **Generate short-term wins** that are visible and unambiguous, and recognize the people involved.
7. **Consolidate gains and produce more change.** Use credibility to change systems and policies; hire, promote and develop change agents.
8. **Anchor new approaches in the culture.** Show the connection between the new behaviours and success.

Kotter's research found most transformations fail at step 1 (not enough urgency) or by declaring victory too soon. LSS project wins are natural "short-term wins" (step 6) in a larger transformation.

::: node adkar_model
name: ADKAR Model
type: Concept
summary: Prosci's individual change model: a person needs Awareness of the need, Desire to participate, Knowledge of how to change, Ability to implement, and Reinforcement to sustain. The first missing element is the "barrier point".
aliases: ADKAR, Prosci ADKAR
part_of: topic_change_management
related: change_management, resistance_to_change, training_plan
:::
| Element | Question | Typical tools |
|---|---|---|
| **A**wareness | Do they understand *why* the change is needed? | Data, VOC, COPQ, town halls |
| **D**esire | Do they *want* to support it? | WIIFM, involvement, sponsor visibility |
| **K**nowledge | Do they know *how*? | Training, documentation |
| **A**bility | *Can* they do it in practice? | Coaching, practice, job aids, time |
| **R**einforcement | Will it *stick*? | Recognition, metrics, standard work, audits |

**Diagnostic use:** score each element 1–5 for a person or group. The first element scoring ≤ 3 is the barrier point; fix it before moving on. Training (K) does not help someone stuck at Desire (D).

::: node beckhard_harris_formula
name: Beckhard-Harris Change Formula
type: Concept
summary: The change equation D × V × F > R: change happens only when Dissatisfaction with the present, a Vision of the future and concrete First steps together outweigh Resistance. If any factor is zero, the change fails.
aliases: Formula for change, D x V x F > R, Gleicher formula
part_of: topic_change_management
related: change_management, resistance_to_change
:::
```formula
D × V × F > R
D = dissatisfaction with the current state
V = vision of what is possible
F = first concrete steps toward the vision
R = resistance (cost of change)
```
Originally formulated by David Gleicher and published by Richard Beckhard and Reuben Harris. Because the factors are **multiplied**, a strong vision cannot compensate for zero dissatisfaction ("why change? things are fine"). LSS data (baseline, COPQ) raises **D**, the future-state map raises **V**, and pilots and quick wins provide **F**.

::: node ge_cap_qxa
name: GE Change Acceleration Process (Q × A = E)
type: Concept
summary: GE's change model, which holds that a project's effectiveness equals the technical quality of the solution times its acceptance (E = Q × A). It provides tools for leading change, creating a shared need, shaping a vision, mobilizing commitment, making change last, monitoring progress and changing systems and structures.
aliases: CAP, Change Acceleration Process, Q x A = E, QxA=E
part_of: topic_change_management
developed_by: org_ge
related: change_management, stakeholder_analysis
:::
```formula
Effectiveness = Quality of solution × Acceptance of solution
```
**Example:** a technically superb solution (Q = 9) that users reject (A = 2) scores 18. A good solution (Q = 7) that people embrace (A = 8) scores 56.

**CAP elements:** leading change → creating a shared need → shaping a vision → mobilizing commitment → making change last → monitoring progress → changing systems and structures.

GE used CAP alongside Six Sigma, because many technically sound projects stalled on acceptance.

::: node stakeholder_analysis
name: Stakeholder Analysis
type: Tool
summary: Identifying the people and groups affected by or able to influence a project, assessing their current versus required level of commitment and their influence, and planning actions to close the gaps.
aliases: Stakeholder commitment matrix, stakeholder map, ARMI
part_of: topic_change_management
phase: Define, Improve, Control
uses: stakeholder_power_interest_grid
feeds: communication_plan
related: stakeholders, resistance_to_change
:::
### Steps
1. List the stakeholders: sponsor, process owner, operators, supervisors, IT, union, customers, suppliers, Finance, regulators.
2. Assess each one's **current** and **required** position: strongly against → moderately against → neutral → moderately supportive → strongly supportive.
3. Assess their **influence/power** and their concerns ("what's in it for them").
4. Plan actions to move key stakeholders from current to required, prioritizing those with high influence and a large gap.
5. Review at each tollgate.

### Example commitment matrix (X = current, O = required)
| Stakeholder | Strongly against | Against | Neutral | Supportive | Strongly supportive | Action |
|---|---|---|---|---|---|---|
| Plant manager | | | X | | O | Show COPQ; ask them to chair the tollgate |
| Shift supervisors | | X | | O | | Involve in data collection; address workload worry |
| Maintenance lead | | | X→O | | | Keep informed |
| IT manager | X | | | O | | Negotiate scope; show small IT ask |

**ARMI variant:** for each phase, classify stakeholders as **A**pprover, **R**esource, **M**ember or **I**nterested party.

::: node communication_plan
name: Communication Plan
type: Tool
summary: A plan specifying what will be communicated about the project, to whom, why, through which channels, how often and by whom, so stakeholders stay informed and engaged throughout DMAIC.
aliases: Project communication plan
part_of: topic_change_management
phase: Define, Improve, Control
related: stakeholder_analysis, change_management, project_charter
:::
| Audience | Message / purpose | Channel | Frequency | Owner |
|---|---|---|---|---|
| Sponsor & champion | Status, risks, decisions needed | Tollgate meeting, 1-page A3 | Each phase + monthly | Black Belt |
| Process operators | Why the project, how they help, results | Team huddle, visual board | Weekly | Process owner + BB |
| Department managers | Scope, resource needs, impacts | Email + staff meeting | Monthly | Champion |
| Customers (if relevant) | Improvements made | Account manager | At Control | Sales |
| Whole organization | Success story | Newsletter / town hall | At closure | Deployment champion |

**Principles:** communicate early and often; tailor to the audience ("what's in it for me"); use two-way channels; repeat key messages through several media; report bad news promptly; celebrate wins.
