<!-- domain: foundations -->
# Foundations & Philosophy

::: node six_sigma
name: Six Sigma
type: Methodology
summary: A data-driven management approach that improves processes by reducing variation and defects. "Six Sigma" is at once a quality metric (3.4 defects per million opportunities), a project methodology (DMAIC/DMADV) and a management system.
aliases: 6σ, 6 Sigma, Six Sigma methodology
part_of: topic_lss_fundamentals
developed_by: person_bill_smith, person_mikel_harry, org_motorola
related: lean, lean_six_sigma, tqm
uses: dmaic, sigma_level, y_equals_f_x
bok: ASQ CSSBB I.A.1 · IASSC 1.1
:::
### Three meanings of "Six Sigma"
1. **A metric.** A process at six sigma has a [[sigma_level|sigma level]] of 6. With the conventional [[sigma_shift|1.5σ long-term shift]] this means about **3.4 defects per million opportunities ([[dpmo|DPMO]])**. Without the shift, ±6σ inside the limits would mean about 0.002 DPMO.
2. **A methodology.** Projects follow [[dmaic|DMAIC]] to improve existing processes and [[dfss|DFSS]] roadmaps such as [[dmadv|DMADV]] to design new ones. Problems are expressed as [[y_equals_f_x|Y = f(X)]].
3. **A management system.** There is a deployment infrastructure ([[belt_system|belts]], [[champion|champions]], [[project_selection_criteria|project selection]] tied to strategy), financial accountability for results, and a culture of decisions based on data.

### Where it came from
Engineer [[person_bill_smith|Bill Smith]] at [[org_motorola|Motorola]] connected field failures to hidden in-process rework in the mid-1980s. Motorola launched its Six Sigma Quality Program in January 1987 under CEO [[person_bob_galvin|Bob Galvin]], and won the first [[event_1988_motorola_baldrige|Baldrige Award]] in 1988. [[person_mikel_harry|Mikel Harry]] developed much of the training and the belt structure. [[org_alliedsignal|AlliedSignal]] (1994) and [[org_ge|GE]] (1995) turned it into a corporate-wide management system. See [[case_motorola_six_sigma]] and [[case_ge_six_sigma]].

### Core principles
Pande, Neuman & Cavanagh's *The Six Sigma Way* (2000) describes six themes:

- genuine focus on the customer;
- data- and fact-driven management;
- process focus, management and improvement;
- proactive management;
- boundaryless collaboration;
- drive for perfection with tolerance for failure.

### Why reducing variation matters
GE's slogan was *"Customers feel the variance, not the mean."* A delivery that averages 3 days but ranges from 1 to 9 days disappoints customers on the long deliveries. Reducing variation:

- moves the whole distribution inside the specification;
- makes outputs predictable;
- lowers the [[cost_of_quality|cost of poor quality]];
- shortens lead time, because rework loops and queues shrink.

### Typical deployment results and critiques
- **Strengths:** a disciplined roadmap, statistical rigour, results validated by Finance, and a common language across functions.
- **Critiques:** bureaucracy and "tool-heads"; slow projects for problems a [[kaizen_event|kaizen]] could fix in days; a possible chilling effect on innovation ([[case_3m_six_sigma_innovation]]); the arbitrary 1.5σ shift; a weak focus on flow and speed (which [[lean]] addresses).

!!! tip "Black Belt insight"
    Do not sell Six Sigma as statistics. Sell it as *a reliable way to solve chronic, expensive problems whose causes are unknown*. If the cause is known, just fix it.

::: node lean
name: Lean
type: Methodology
summary: A customer-focused management system, derived from the Toyota Production System, that maximizes value by eliminating waste and making work flow at the pull of customer demand, while respecting and developing people.
aliases: Lean production, Lean manufacturing, Lean thinking, Lean management
part_of: topic_lss_fundamentals
developed_by: org_toyota, person_ohno, person_shingo, person_krafcik, person_womack_jones
related: toyota_production_system, lean_five_principles, lean_six_sigma
uses: value_stream_map, eight_wastes, kanban, continuous_flow
bok: ASQ CSSBB I.A.1 · IASSC 1.4
:::
### Definition
Lean is "doing more with less": less time, inventory, space, effort and capital, while delivering exactly what customers want. It does this by removing **waste (muda)**, unevenness (**mura**) and overburden (**muri**) (see [[muda_mura_muri]]).

### Origin
- Developed at [[org_toyota|Toyota]] from the 1940s to the 1970s by [[person_ohno|Taiichi Ohno]], [[person_eiji_toyoda|Eiji Toyoda]], [[person_shingo|Shigeo Shingo]] and others, as the [[toyota_production_system|Toyota Production System]].
- The word **"lean"** was coined by MIT researcher [[person_krafcik|John Krafcik]] in 1988 ([[event_1988_lean_coined]]).
- It was popularized by *The Machine That Changed the World* (1990) ([[event_1990_machine_changed_world]]) and *Lean Thinking* (1996) ([[event_1996_lean_thinking]]).

### The five principles
1. [[lean_five_principles|Specify **value**]] from the customer's view.
2. Identify the **value stream** and remove steps that do not create value.
3. Make the remaining steps **flow**.
4. Let the customer **pull** value.
5. Pursue **perfection** continuously.

### Signature tools
[[value_stream_map|VSM]], [[five_s|5S]], [[standard_work]], [[kanban]], [[smed|SMED]], [[tpm|TPM]], [[poka_yoke|poka-yoke]], [[heijunka]], [[kaizen_event|kaizen events]], [[a3_report|A3]], [[gemba_walk|gemba walks]].

### Key metrics
[[lead_time|Lead time]], [[process_cycle_efficiency|process cycle efficiency]], [[wip|WIP]] and inventory turns, [[takt_time|takt]] vs [[cycle_time|cycle time]], [[oee|OEE]], [[first_pass_yield|first-pass yield]].

### Why it works (Little's Law)
By [[littles_law|Little's Law]], lead time = WIP ÷ throughput. Cutting WIP and batch sizes cuts lead time directly, without anyone working faster. Smaller WIP also exposes problems that inventory used to hide (Ohno's "lowering the water level to reveal the rocks").

### Common misconceptions
- *"Lean = headcount reduction."* When Lean is used to cut jobs, employees stop contributing ideas, and it usually fails. Toyota's system rests on [[respect_for_people]].
- *"Lean is only for factories."* See [[lean_service]], [[lean_healthcare]] and [[case_virginia_mason]].
- *"Lean is a toolkit."* The tools are countermeasures inside a management system of [[standard_work|standards]], [[leader_standard_work|leader routines]] and daily [[kaizen]].

::: node lean_six_sigma
name: Lean Six Sigma
type: Methodology
summary: An integrated improvement approach that combines Lean's focus on speed, flow and waste elimination with Six Sigma's focus on variation reduction, statistical rigour and project discipline, usually within the DMAIC framework.
aliases: LSS, Lean 6 Sigma
part_of: topic_lss_fundamentals
extends: six_sigma, lean
developed_by: person_michael_george
related: dmaic, lean_vs_six_sigma
bok: ASQ CSSBB I.A.2 · IASSC 1.4
:::
### The integration logic
- Six Sigma alone can make a process **capable** without making it **fast**: a highly capable process can still hold weeks of WIP.
- Lean alone can make a process **fast** without making it **capable**: flow breaks down when variation and defects are high.
- **Variation and waste feed each other.** Variable arrival and process times create queues ([[littles_law|Little's Law]], queueing theory), and defects create rework loops (the [[hidden_factory]]). Fixing both together is more powerful than fixing either alone.

[[person_michael_george|Michael L. George]]'s book *Lean Six Sigma: Combining Six Sigma Quality with Lean Speed* (2002) popularized the combined approach.

### How it looks in practice
| DMAIC phase | Lean contribution | Six Sigma contribution |
|---|---|---|
| Define | Value and customer definition, value stream scope | Charter, VOC→CTQ, SIPOC |
| Measure | VSM, lead time, WIP, PCE, takt | Data plan, MSA, capability, DPMO |
| Analyze | Waste analysis, constraint/bottleneck, VA/NVA | Hypothesis tests, regression, root cause verification |
| Improve | Flow, pull, SMED, 5S, standard work, kaizen events | DOE, optimization, pilots with statistical verification |
| Control | Visual management, poka-yoke, leader standard work | SPC, control plans, response plans |

### Project types under an LSS deployment
- **Just-do-it:** quick fixes when the cause and the solution are known.
- **[[kaizen_event|Kaizen events]]:** 3–5 days, waste and flow in a defined area.
- **[[dmaic|DMAIC]] projects:** 3–6 months, complex problems with unknown causes.
- **[[dfss|DFSS]]:** new designs.

See [[choosing_a_methodology]].

::: node lean_vs_six_sigma
name: Lean vs Six Sigma
type: Concept
summary: Side-by-side comparison of Lean (waste, flow, speed) and Six Sigma (variation, defects, statistical control), showing how they complement each other.
aliases: Lean versus Six Sigma
part_of: topic_lss_fundamentals
contrasts_with: lean_six_sigma
related: lean, six_sigma
:::
| Dimension | Lean | Six Sigma |
|---|---|---|
| Core aim | Remove waste, speed up flow | Reduce variation and defects |
| Enemy | Muda, mura, muri | Variation (σ), defects |
| Key question | "Why does this take so long?" | "Why is this not right every time?" |
| Primary metrics | Lead time, PCE, WIP, takt, OEE | DPMO, sigma level, Cpk, COPQ |
| Typical tools | VSM, 5S, kanban, SMED, standard work, poka-yoke | Statistics, MSA, hypothesis tests, regression, DOE, SPC |
| Project style | Fast kaizen events, daily kaizen, broad participation | Structured DMAIC projects led by trained belts |
| Data intensity | Moderate (observation, time studies) | High (statistical inference) |
| Origin | Toyota (TPS), Ohno, Shingo | Motorola, GE, Bill Smith, Mikel Harry |
| Typical risk | Treating it as a toolkit; "Lean = layoffs" | Bureaucracy; over-analysis of simple problems |

**Bottom line:** use Lean thinking to see waste and flow, and Six Sigma rigour when causes are hidden in variation. The two share [[pdca|PDCA]]-style learning and a deep focus on the [[customer]].

::: node quality_definition
name: Definitions of Quality
type: Concept
summary: The main definitions of quality: Juran's fitness for use, Crosby's conformance to requirements, Deming's customer needs present and future, Taguchi's loss to society, ISO 9000's fulfilment of requirements, and Garvin's eight dimensions.
aliases: Quality, what is quality, Garvin's eight dimensions
part_of: topic_lss_fundamentals
related: voice_of_customer, taguchi_loss_function, crosby_absolutes, juran_trilogy
:::
| Source | Definition | Implication |
|---|---|---|
| [[person_juran|Joseph Juran]] | **Fitness for use** | Quality is judged in use by the customer |
| [[person_crosby|Philip Crosby]] | **Conformance to requirements** | Define requirements clearly, then meet them every time ([[crosby_absolutes|zero defects]]) |
| [[person_deming|W. E. Deming]] | Meeting the needs of the customer, **present and future** | Understand the customer deeply and improve continuously |
| [[person_taguchi|Genichi Taguchi]] | Avoiding **loss to society** after the product is shipped | Any deviation from target costs something ([[taguchi_loss_function]]) |
| [[person_feigenbaum|Armand Feigenbaum]] | The composite of product and service characteristics that meet customer expectations | Quality is everyone's job ([[feigenbaum_total_quality_control]]) |
| ISO 9000 | Degree to which a set of inherent characteristics fulfils requirements | Requirements can be stated, implied or obligatory |

### Garvin's eight dimensions of quality (HBR, 1987)
1. **Performance:** primary operating characteristics (a car's acceleration).
2. **Features:** secondary characteristics ("bells and whistles").
3. **Reliability:** probability of not failing over a period ([[reliability]]).
4. **Conformance:** meeting specifications ([[process_capability]]).
5. **Durability:** amount of use before the product deteriorates.
6. **Serviceability:** speed, courtesy and ease of repair.
7. **Aesthetics:** look, feel, sound.
8. **Perceived quality:** reputation and brand.

!!! tip "Black Belt insight"
    In the [[kano_model]], conformance is mostly a *must-be* attribute: nobody thanks you for it, but everyone punishes its absence. Six Sigma secures conformance and reliability. [[dfss|DFSS]] and [[qfd|QFD]] address performance and features.

::: node process
name: Process
type: Concept
summary: A repeatable set of interrelated activities that transforms inputs from suppliers into outputs for customers, adding value along the way. Every product and service is the output of a process.
aliases: Business process, work process
part_of: topic_lss_fundamentals
related: sipoc, process_hierarchy, y_equals_f_x, process_owner
:::
### Anatomy
- **Suppliers → Inputs → Process steps → Outputs → Customers.** This is the [[sipoc|SIPOC]] view.
- Inputs include the classic **6Ms**: Man/people, Machine, Method, Material, Measurement and Mother Nature/environment. These also form the categories of the [[cause_effect_diagram|fishbone diagram]].
- Every process has **variation** in its outputs ([[variation]]), an **owner** ([[process_owner]]), **customers** with requirements ([[ctq|CTQs]]) and **metrics**.

### Types of process
| Type | Examples | Typical Ys |
|---|---|---|
| Manufacturing | Machining, molding, assembly | Dimensions, strength, defects, yield |
| Transactional | Invoicing, order entry, claims | Cycle time, errors, cost per transaction |
| Service | Call centre, hospital ED, hotel | Wait time, satisfaction, first-contact resolution |
| Design / knowledge work | Software, engineering change | Lead time, escaped defects, rework |

### Process vs procedure
A **process** is *what* is done to transform inputs into outputs. A **procedure** is a documented way of doing it ([[process_documentation]]). An organization can have a well-written procedure for a poorly designed process.

### Process thinking
Deming estimated that most problems (he suggested 85–94%) come from the system (the process), not from the people working in it. So "fix the process, not the person". See [[common_cause_variation]] and [[systems_thinking]].

::: node customer
name: Customer (Internal & External)
type: Concept
summary: Anyone who receives the output of a process. External customers buy or use the final product. Internal customers are the next process or department, and as Ishikawa put it, "the next process is your customer."
aliases: Internal customer, external customer, end user
part_of: topic_lss_fundamentals
related: voice_of_customer, customer_identification, stakeholders, sipoc
:::
### Types of customer
- **External customers:** end users, consumers, distributors, retailers, regulators (as "customers" of compliance).
- **Internal customers:** downstream departments, the next operation on a line, colleagues who use your report.
- **Stakeholders** are broader: anyone affected by the process (employees, shareholders, community). See [[stakeholders]].

### Why the distinction matters
- Internal handoffs are where errors and delays build up. Treating the next step as a customer, with explicit requirements, aligns the whole value stream.
- In a [[sipoc|SIPOC]], the "C" column must list *every* customer segment, because different segments often have conflicting [[ctq|CTQs]]. For example, Finance wants an invoice that is accurate and on time, while the end customer wants it simple and clear.

### Example
For a hospital pharmacy:

- external customers: patients, prescribing physicians, payers;
- internal customers: nurses on the ward who administer the medications;
- the nurse's CTQs might be "correct dose, labelled, delivered within 60 minutes of order".

::: node defect
name: Defect
type: Concept
summary: Any failure of a product or service to meet a customer requirement (a CTQ specification). A single unit can contain several defects.
aliases: Nonconformity, nonconformance, error
part_of: topic_lss_fundamentals
contrasts_with: defective
related: opportunity, dpu, dpmo, ctq, c_chart, u_chart
:::
### Definition
A **defect** (nonconformity) is a characteristic that does not meet its requirement: a dimension outside tolerance, a typo on an invoice, a missing item in an order, a call answered after 60 seconds when the CTQ is ≤ 60 s.

### Defects vs defectives
- Count **defects** when one unit can have several flaws (scratches on a car door, errors on a form). They are modelled with the [[poisson_distribution|Poisson]] distribution and charted with [[c_chart|c]] or [[u_chart|u]] charts.
- Count **[[defective|defectives]]** when each unit is simply good or bad. They are modelled with the [[binomial_distribution|binomial]] distribution and charted with [[p_chart|p]] or [[np_chart|np]] charts.

### Operational definition is everything
"Scratch" must be defined: how long, how deep, visible from what distance, under what light. Without an [[operational_definition|operational definition]], two inspectors will count different defects, and the [[attribute_agreement_analysis]] will fail.

### Defect metrics
[[dpu|DPU]] = defects ÷ units · [[dpo|DPO]] = defects ÷ (units × opportunities) · [[dpmo|DPMO]] = DPO × 10⁶.

::: node defective
name: Defective
type: Concept
summary: A unit that fails to meet requirements because it contains one or more defects. The unit is classified as nonconforming as a whole.
aliases: Nonconforming unit, reject
part_of: topic_lss_fundamentals
contrasts_with: defect
related: binomial_distribution, p_chart, np_chart, first_pass_yield
:::
A **defective** (nonconforming unit) is judged pass/fail as a whole. A car door with 3 scratches is **1 defective** with **3 defects**.

- Proportion defective: p = defectives ÷ units inspected. This is binomial data ([[binomial_distribution]]).
- Charted with [[p_chart|p charts]] (variable sample size) or [[np_chart|np charts]] (constant sample size).
- Yield = 1 − p, for example [[first_pass_yield|first-pass yield]].
- Capability for defectives is reported as % defective, PPM or the equivalent Z ([[attribute_capability]]).

!!! warning "Common exam trap"
    "Percent defective" and "DPMO" are not interchangeable. 2% defective units with an average of 1.5 defects each is 30,000 defects per million **units**. DPMO divides by **opportunities**, which gives a smaller number.

::: node opportunity
name: Opportunity (for a Defect)
type: Concept
summary: A measurable chance for a defect to occur in a unit, that is, a CTQ characteristic that can fail. Counting opportunities lets processes of different complexity be compared with DPMO.
aliases: Defect opportunity, opportunities for error
part_of: topic_lss_fundamentals
related: dpo, dpmo, defect, ctq
:::
### Why opportunities?
A printed circuit board with 1,000 solder joints is much more complex than a washer. Dividing defects by opportunities normalizes for complexity, so you can compare an assembly, an invoice and a surgery on one scale ([[dpmo|DPMO]], [[sigma_level|sigma level]]).

### Rules for counting opportunities
1. Count only characteristics that are **critical to the customer** ([[ctq|CTQ]]) and that can actually fail.
2. An opportunity must be **measurable and inspectable**.
3. Count each opportunity type once per unit. Do not count the same failure twice.
4. **Fix the definition and keep it fixed.** Changing the opportunity count changes the DPMO.

### Gaming risk
Inflating opportunities (counting every keystroke on a form as an opportunity) makes DPMO look small and the sigma level look high. Many practitioners therefore prefer DPU or % defective for internal tracking, and use DPMO only for cross-process benchmarking.

### Example
An invoice has 6 CTQ fields (customer, address, PO number, item, quantity, price). One field per invoice is one opportunity, so there are 6 opportunities per invoice. 1,000 invoices with 45 field errors gives DPO = 45 ÷ 6,000 = 0.0075 and DPMO = 7,500 (about a 3.9σ process).

::: node y_equals_f_x
name: Y = f(X) (Transfer Function)
type: Concept
summary: The central model of Six Sigma: an output (Y) is a function of its inputs and process variables (Xs) plus noise. Controlling the vital few Xs controls Y.
aliases: Y=f(x), transfer function, big Y little y, vital few Xs, KPOV KPIV
part_of: topic_lss_fundamentals
related: cause_effect_matrix, simple_linear_regression, design_of_experiments, ctq_tree
:::
### The idea
**Y = f(X₁, X₂, …, Xₖ) + ε**

- **Y** is the output, also called the dependent variable, response, effect, symptom, or **KPOV** (key process output variable). Examples: cycle time, defect rate, diameter, customer satisfaction.
- **Xs** are the inputs, also called independent variables, causes, factors, or **KPIVs** (key process input variables). Examples: temperature, operator, supplier, form design.
- **ε** is noise: unexplained, uncontrolled variation.

Instead of inspecting Y (reactive), you find and control the **vital few Xs** (proactive). If the Xs are controlled, Y follows.

### Big Y → little y → X (the Y-to-X tree)
- **Big Y:** a business or customer metric, for example "customer satisfaction" or "on-time delivery".
- **Little y:** the project metric that drives the Big Y, for example "order entry cycle time".
- **Xs:** process variables that drive the little y, for example "order completeness", "staffing level", "system downtime".

### How each phase uses it
| Phase | Role of Y = f(X) |
|---|---|
| Define | Define Y (CTQ, operational definition, target) |
| Measure | Measure Y and list potential Xs ([[cause_effect_matrix]], [[fmea]]) |
| Analyze | Find which Xs matter, using data ([[hypothesis_testing]], [[simple_linear_regression|regression]]) |
| Improve | Quantify f with [[design_of_experiments|DOE]] and set the optimal X levels |
| Control | Control the critical Xs ([[control_plan]], [[statistical_process_control|SPC]] on Xs) |

### Example
Y = coating thickness (µm). Candidate Xs: line speed, bath temperature, viscosity, operator, shift.

A regression finds Thickness = 42.1 − 0.85·Speed + 0.31·Temp, with R² = 0.81. Speed and temperature are the vital few. Operator and shift are not significant. So the control plan focuses on speed and temperature, not on retraining operators.

::: node sigma_level
name: Sigma Level (Process Sigma)
type: Metric
summary: A process performance scale that expresses the defect rate as the number of standard deviations (Z) between the process mean and the nearest specification limit. By convention it includes a 1.5σ shift, so 6σ = 3.4 DPMO, 5σ = 233, 4σ = 6,210 and 3σ = 66,807.
aliases: Sigma level, process sigma, Z-score of a process, short-term sigma
part_of: topic_lss_fundamentals
measures: process_capability
uses: dpmo, standard_normal_z, sigma_shift
related: sigma_conversion_table, z_bench
bok: IASSC 1.2 · ASQ CSSBB V.F
requires: dpmo, standard_normal_z, sigma_shift
phase: Measure, Control
:::
### Definition
The sigma level is the **Z value of a process** reported in short-term terms:

```formula
Z_LT = Φ⁻¹(1 − DPO)         (long-term Z from the observed defect rate)
Sigma level (Z_ST) = Z_LT + 1.5
```
Φ⁻¹ is the inverse standard normal cumulative distribution function ([[standard_normal_z]]). The +1.5 converts long-term observed performance into the short-term capability convention ([[sigma_shift]]).

### Reference values (with the 1.5σ shift)
| Sigma level | DPMO | Yield |
|---|---|---|
| 1 | 691,462 | 30.9% |
| 2 | 308,538 | 69.1% |
| 3 | 66,807 | 93.32% |
| 4 | 6,210 | 99.379% |
| 5 | 233 | 99.9767% |
| 6 | 3.4 | 99.99966% |

See the computed [[sigma_conversion_table]] for a finer table.

### Worked example
An accounts-payable process handles 25,000 invoices, each with 5 CTQ fields (opportunities), and 230 field errors are found.

- DPO = 230 ÷ (25,000 × 5) = 0.00184, so DPMO = 1,840.
- Z_LT = Φ⁻¹(1 − 0.00184) ≈ 2.90.
- Sigma level ≈ 2.90 + 1.5 = **4.4σ**.

### Using it well
- Sigma level is a **communication** metric for comparing unlike processes. To *manage* a process, use the natural metric (DPU, % defective, Cpk, cycle time).
- Always state whether the shift was applied, and whether the data are short-term or long-term.
- For continuous data, the equivalent short-term measure is 3 × [[cpk|Cpk]] (a Cpk of 2.0 is 6σ short-term).

::: node sigma_shift
name: 1.5 Sigma Shift
type: Concept
summary: The Six Sigma convention that a process mean drifts by about 1.5 standard deviations over the long term, so a process with ±6σ short-term capability is assumed to produce 3.4 DPMO in the long term rather than 0.002 DPMO.
aliases: 1.5σ shift, sigma shift, long-term shift, Motorola shift
part_of: topic_lss_fundamentals
related: sigma_level, within_vs_overall_sigma, pp, ppk
developed_by: org_motorola, person_mikel_harry
:::
### What it says
- Short-term data (rational subgroups, few sources of variation) understate long-term variation. Over months, tool wear, material lots, operators and environment add variation and drift.
- Motorola assumed this drift is equivalent to the mean moving **1.5σ** toward a specification limit.
- A process with 6σ between the mean and the nearest limit short-term is therefore treated as having 4.5σ long-term: one-sided P(Z > 4.5) ≈ 3.4 × 10⁻⁶, which is **3.4 DPMO**.

```formula
Z_ST = Z_LT + 1.5
6σ short-term  →  Z_LT = 4.5  →  P(defect) = 1 − Φ(4.5) ≈ 3.4 ppm
```

### Origin and controversy
- The figure comes from Motorola's empirical experience (Bill Smith's observations), later justified by [[person_mikel_harry|Mikel Harry]] with tolerance-stacking arguments.
- Critics, notably statistician Donald Wheeler, argue it is arbitrary. Real processes may shift more or less, and a process under good SPC should be detected long before it shifts 1.5σ.
- The true long-term vs short-term relationship should be **measured**, by comparing [[within_vs_overall_sigma|σ within vs σ overall]] (Cp vs Pp, Cpk vs Ppk).

### Practical guidance
- Know the convention, because it is used throughout DPMO and sigma tables.
- When you have real long-term data, report Ppk and the observed PPM directly. Do not add or subtract 1.5 by habit.
- For an exam: "short-term sigma = long-term Z + 1.5".

<!-- ------------------------------------------------------------ variation -->
::: node variation
name: Variation
type: Concept
summary: The natural differences between outputs of a process over time. No two products, transactions or service encounters are exactly alike. Variation is the enemy of quality, and Six Sigma's main target.
aliases: Process variation, variability, dispersion, spread
part_of: topic_variation
related: common_cause_variation, special_cause_variation, standard_deviation, statistical_process_control
:::
### Why variation matters
- Customers experience individual outcomes, not averages. A process can hit its average target and still fail customers in its tails.
- Variation creates **defects** (tails beyond specs), **waste** (rework, buffers, inspection), **queues** (variable arrivals and service times) and **unpredictability** (more safety stock, longer quoted lead times).
- [[person_taguchi|Taguchi]] showed that even variation **within** specification causes loss ([[taguchi_loss_function]]).

### Two kinds of variation (Shewhart, Deming)
| | [[common_cause_variation|Common cause]] | [[special_cause_variation|Special cause]] |
|---|---|---|
| Also called | Chance, random, natural, inherent | Assignable, unnatural, exceptional |
| Source | Many small causes built into the system | Specific, identifiable events |
| Pattern | Stable, predictable within limits | Unpredictable: points outside limits, runs, trends |
| Who fixes | Management, by changing the system (DMAIC) | Local people, by finding and removing the cause |
| Wrong response | Reacting to individual points ([[tampering]]) | Ignoring it as "normal" |

### Measuring variation
[[range_stat|Range]], [[variance]], [[standard_deviation]], [[coefficient_of_variation]], [[quartiles_iqr|IQR]]. Over time: [[control_chart|control charts]]. By source: [[variance_components]], [[multi_vari_analysis]], [[gage_rr]].

### Reducing variation
1. Remove special causes, which makes the process [[process_stability|stable]].
2. Then reduce common-cause variation by changing the system: find the critical Xs (Analyze), set them optimally and make the design robust (Improve: [[design_of_experiments|DOE]], [[robust_design]]), then control them (Control).

::: node common_cause_variation
name: Common Cause Variation
type: Concept
summary: Variation from the many small, ever-present causes inherent in a process's design and operation. It produces a stable, predictable distribution, and it can only be reduced by changing the system.
aliases: Chance cause, random variation, natural variation, inherent variation, noise
part_of: topic_variation
contrasts_with: special_cause_variation
related: process_stability, control_chart, tampering
developed_by: person_shewhart
:::
### Characteristics
- Comes from many sources, each contributing a little: small fluctuations in material, temperature, operator technique, measurement, and so on.
- The process is **in statistical control**: points fall randomly within the [[control_limits|control limits]] with no non-random patterns.
- The future is **predictable** within limits. That is the point of [[process_stability|stability]].

### Management implications
- [[person_deming|Deming]] estimated that most problems belong to the system (management's responsibility), with only a small share due to special causes.
- Blaming or rewarding individuals for common-cause results is unfair and ineffective. See the [[red_bead_experiment]].
- Adjusting the process after each common-cause deviation is **[[tampering]]**, and it increases variation ([[funnel_experiment]]).
- To reduce common-cause variation, change the system: better materials, equipment, methods, training, design. That is what a [[dmaic|DMAIC]] project does.

### Example
A call centre's daily average handle time varies between 5.8 and 6.6 minutes, always inside its control limits. The supervisor praises the team on 5.8-minute days and holds a "performance talk" on 6.6-minute days. Neither changes anything, because the variation is common cause. Reducing handle time needs a change to the system, for example a better knowledge base or simpler authentication.

::: node special_cause_variation
name: Special Cause Variation
type: Concept
summary: Variation caused by specific, identifiable events outside the normal process, such as a broken tool, a new supplier lot, an untrained operator or a power surge. It shows up on control charts as points outside the limits or non-random patterns.
aliases: Assignable cause, exceptional variation, unnatural variation, signal
part_of: topic_variation
contrasts_with: common_cause_variation
detects: process_stability
related: control_chart, western_electric_rules, ocap
developed_by: person_shewhart
:::
### How to recognize it
On a [[control_chart]] (see [[western_electric_rules]] and [[nelson_rules]]):

- a point beyond the 3σ control limits;
- a run of 7–9 points on one side of the centre line (a shift);
- 6–7 points steadily increasing or decreasing (a trend);
- other non-random patterns: cycles, stratification, mixtures.

### How to respond
1. **Investigate immediately.** The trail is warmest right after the signal. Use the [[ocap|out-of-control action plan]].
2. Find the assignable cause (what changed? check the 6Ms and the log book).
3. Remove it if it is harmful. If it is beneficial, build it into the process.
4. Prevent recurrence, then recompute the control limits only if the process has fundamentally changed.

### Example
A filling line's weight chart shows 8 consecutive points above the centre line starting Tuesday 14:00. Investigation finds a new density lot of the product. Changing the volumetric setpoint for that lot restores the centring, and the [[control_plan]] now requires a density check at every lot change.

::: node voice_of_process
name: Voice of the Process (VOP)
type: Concept
summary: What the process actually delivers, expressed by its natural variation (control limits, typically mean ± 3σ). Capability analysis compares it with the voice of the customer (specification limits).
aliases: VOP, natural process limits, process voice
part_of: topic_variation
contrasts_with: voice_of_customer
related: control_limits, specification_limits, process_capability, control_vs_spec_limits
:::
- **Voice of the process:** control limits / natural tolerance (μ ± 3σ) computed **from data**.
- **Voice of the customer:** [[specification_limits|specification limits]] set **by the customer** (LSL, USL, target).
- **[[process_capability|Capability]]** = VOC ÷ VOP. For example, [[cp|Cp]] = (USL − LSL) ÷ 6σ.

A process can be:

- **stable but not capable** (it predictably makes defects): needs a system change;
- **capable but unstable** (it makes good parts until it doesn't): needs SPC and special-cause control;
- **both** (the goal), or **neither** (stabilize first).

!!! warning "Never mix the two voices"
    Do not draw specification limits on a control chart of averages, and do not use control limits as specifications. See [[control_vs_spec_limits]].

::: node tampering
name: Tampering (Over-adjustment)
type: Concept
summary: Adjusting a stable process in response to common-cause variation, as if each deviation were a signal. Tampering increases variation; in Deming's funnel experiment, compensating adjustments roughly double the variance.
aliases: Over-adjustment, overcontrol, knob twiddling
part_of: topic_variation
related: funnel_experiment, common_cause_variation, statistical_process_control
:::
### Examples of tampering
- An operator re-centres a machine after every part that is a bit above or below nominal.
- A manager changes staffing every week based on last week's (random) volume.
- Sales targets are "corrected" monthly after normal fluctuations.
- Policies are rewritten after every single complaint.

### Why it hurts
When the deviations are random, an adjustment equal to the last deviation adds a new independent random error. For Rule 2 of the [[funnel_experiment]], Var(new) = 2σ², so σ grows by √2 ≈ 41%.

### The cure
- Use a [[control_chart]]: act only on signals ([[special_cause_variation]]).
- Reduce common-cause variation through a structured project.
- Feedback control can be legitimate (for example, compensating for known tool wear), but it should be designed with engineering process control logic, not done by instinct.

::: node funnel_experiment
name: Deming's Funnel Experiment
type: Concept
summary: A demonstration, popularized by Deming, that dropping marbles through a funnel onto a target and "correcting" the funnel position after each drop by three different rules always makes results worse than leaving the stable process alone.
aliases: Funnel experiment, Nelson funnel, four rules of the funnel
part_of: topic_variation
illustrates: tampering, common_cause_variation
developed_by: person_deming
:::
### Setup
A funnel is held above a target on a table. Marbles are dropped through it and their landing points are marked. Four rules for moving the funnel are compared:

| Rule | Adjustment after each drop | Result |
|---|---|---|
| 1 | **Leave the funnel over the target** | Stable, smallest variation (the baseline) |
| 2 | Move the funnel from **its current position** by minus the last error | Stable but variance ×2 (σ ×1.41) |
| 3 | Set the funnel **relative to the target** at minus the last error (over-correct) | Unstable: oscillates and explodes |
| 4 | Set the funnel **over the last landing spot** | Random walk: drifts away without limit |

### Real-world analogues
- **Rule 2:** an operator compensates for the last part's error, or a budget is adjusted by last month's variance.
- **Rule 3:** over-reactive policy swings, the "bullwhip" in supply chains.
- **Rule 4:** "train the trainer" chains where each generation copies the last (skills drift), or cutting each part to match the previous part instead of a master.

{{example:funnel_rules}}

::: node red_bead_experiment
name: Deming's Red Bead Experiment
type: Concept
summary: Deming's classroom demonstration in which "willing workers" scoop beads (about 20% red = defects) with a paddle. Defect counts vary by chance alone, which shows that rewarding, punishing or ranking workers for results produced by the system is futile.
aliases: Red bead experiment, red beads
part_of: topic_variation
illustrates: common_cause_variation, system_of_profound_knowledge, binomial_distribution
developed_by: person_deming
:::
### How it runs
- A box holds white beads mixed with about 20% red beads (the "defects" that come with the supplier's material).
- Six "willing workers" each dip a paddle with 50 holes into the box once a day for several "days". Inspectors count the red beads, and a recorder posts the results.
- Management uses slogans ("zero defects!"), merit pay, warnings and firings: the best workers are praised, the worst are put on probation, and eventually the "worst" are fired.

### What it shows
- Counts vary between about 3 and 17 red beads per paddle. This is pure **binomial** variation with n = 50 and p ≈ 0.2: mean 10, σ = √(50 × 0.2 × 0.8) ≈ 2.8, and 3σ limits ≈ 1.5 to 18.5.
- Every result is inside the control limits, so worker differences are random. The "best" worker this week is not the best next week.
- The only way to reduce red beads is to **change the system**: the supplier's mix, the method, the tools. That is management's job.

### Lessons for Black Belts
- Ranking people on outputs driven by common causes is unfair and destructive (see Deming's points 8, 10, 11 and 12 in [[deming_14_points]]).
- Put the data on a [[control_chart]] before praising or blaming anyone.

{{example:red_bead_sim}}

::: node systems_thinking
name: Systems Thinking
type: Concept
summary: Viewing an organization as a system of interdependent processes aimed at a common aim, where optimizing one part in isolation (suboptimization) can harm the whole.
aliases: System view, appreciation for a system, suboptimization
part_of: topic_variation
related: system_of_profound_knowledge, theory_of_constraints, value_stream_map
:::
### Key ideas
- A **system** is a network of interdependent components that work together toward an aim (Deming).
- **Suboptimization:** each department maximizing its own metric can lower overall performance. Purchasing buys the cheapest part and the plant pays in scrap. A machine runs at maximum output and builds inventory nobody needs.
- **Feedback loops and delays** create counter-intuitive behaviour (Peter Senge, *The Fifth Discipline*, 1990). Supply chain oscillation (the "bullwhip effect") is the classic example.
- The output of a system is limited by its **constraint** ([[theory_of_constraints]]).

### Tools that build a system view
[[sipoc]], [[value_stream_map]], [[process_hierarchy]], [[interrelationship_digraph]], [[balanced_scorecard]], [[x_matrix]].

### Implications for projects
- Define metrics at the value-stream level, not the department level.
- Track **[[project_metrics|secondary/consequential metrics]]** so that improving the project Y does not hurt something else.
- Scope projects to address constraints where possible. Improving a non-constraint does not raise system throughput.

<!-- ------------------------------------------------------- methodologies -->
::: node dmaic
name: DMAIC
type: Methodology
summary: The five-phase Six Sigma roadmap for improving existing processes: Define, Measure, Analyze, Improve, Control. Each phase ends with a tollgate review of its deliverables.
aliases: Define-Measure-Analyze-Improve-Control, DMAIC roadmap, MAIC
part_of: topic_methodologies
related: six_sigma, lean_six_sigma, tollgate_review
contrasts_with: pdca
uses: define, measure, analyze, improve, control
bok: ASQ CSSBB I.A.2 · IASSC 1.0–5.0 · ISO 13053-1
:::
### The phases
| Phase | Objective | Main deliverables |
|---|---|---|
| **[[define|Define]]** | Define problem, customer, CTQs, scope, goal, team | Charter, SIPOC, VOC/CTQ, stakeholder plan |
| **[[measure|Measure]]** | Measure current performance with trustworthy data | Process map, data plan, MSA, baseline, capability |
| **[[analyze|Analyze]]** | Identify and verify root causes | Verified Xs with evidence and size of effect |
| **[[improve|Improve]]** | Develop, optimize, pilot and implement solutions | Piloted solution, DOE results, implementation plan |
| **[[control|Control]]** | Sustain and hand over | Control plan, SPC, SOPs, training, handover, benefits |

### Origins
Motorola's original problem-solving roadmap is usually described as **MAIC** (Measure, Analyze, Improve, Control). The Define phase is commonly credited to GE's deployment in the late 1990s, to fix poorly framed projects. [[iso_13053|ISO 13053-1]] (2011) standardized DMAIC internationally.

### Why it works
- It **delays solutions** until causes are verified, which counters the "jump to solution" habit.
- **Tollgates** ([[tollgate_review]]) force evidence and keep the sponsor engaged.
- It is **iterative**: an Analyze finding can send the team back to Measure (for example, a need for new data).
- It connects naturally with [[y_equals_f_x|Y = f(X)]]: define Y → measure Y → find the Xs → optimize the Xs → control the Xs.

### When to use it
Use DMAIC for an **existing process** with a measurable performance gap, an **unknown root cause**, available data, and a problem big enough to justify 3–6 months. Do not use it when the solution is known (just do it), for a new design ([[dfss|DFSS]]), or for a quick waste removal ([[kaizen_event]]). See [[choosing_a_methodology]].

### DMAIC vs PDCA
DMAIC is essentially a detailed, statistically equipped expansion of [[pdca|PDCA]]: Define+Measure+Analyze ≈ Plan, Improve ≈ Do+Check, Control ≈ Act.

### Example roadmap durations (typical, not fixed)
Define 2–4 weeks · Measure 3–6 weeks · Analyze 3–6 weeks · Improve 4–8 weeks · Control 4–8 weeks (including monitoring). See the [[topic_example_projects|example projects]].

::: node pdca
name: PDCA / PDSA Cycle
type: Methodology
summary: The Plan-Do-Check-Act (or Plan-Do-Study-Act) cycle of iterative improvement, derived from Shewhart's scientific-method cycle and taught in Japan by Deming. It is the basis of kaizen, A3 thinking and DMAIC.
aliases: PDCA, PDSA, Deming cycle, Deming wheel, Shewhart cycle, SDCA
part_of: topic_methodologies
developed_by: person_shewhart, person_deming
related: dmaic, a3_report, kaizen
:::
### The four steps
1. **Plan:** understand the problem and current state, analyze causes, and plan a countermeasure with a prediction ("if we do X, Y will improve by Z").
2. **Do:** try the countermeasure, preferably small-scale (a pilot).
3. **Check / Study:** compare the results with the prediction and learn why they differ.
4. **Act:** adopt it (standardize), adapt it, or abandon it, and start the next cycle.

### History
- [[person_shewhart|Shewhart]] (1939) described specification → production → inspection as a cycle of the scientific method.
- [[person_deming|Deming]] presented it in Japan in 1950 as the "Shewhart cycle". Japanese managers turned it into PDCA, also called the Deming wheel.
- Deming later preferred **PDSA**: "Study" emphasizes learning and comparison with a prediction, not just "checking".

### SDCA: holding the gains
**Standardize-Do-Check-Act** maintains a standard. PDCA improves it. Lean organizations alternate the two: improve (PDCA), then stabilize (SDCA), then improve again.

### PDCA vs DMAIC
PDCA is lighter and faster, suits small and frequent improvements, and is the logic of the [[a3_report|A3]] and daily [[kaizen]]. [[dmaic|DMAIC]] adds rigour (MSA, statistical verification, tollgates) for complex problems.

::: node tqm
name: Total Quality Management (TQM)
type: Methodology
summary: A management philosophy of the 1980s–90s in which the whole organization continuously improves processes, products and culture to meet customer needs, based on the ideas of Deming, Juran, Feigenbaum, Crosby and Ishikawa.
aliases: TQM, Total Quality, TQC
part_of: topic_methodologies
influenced: six_sigma
related: feigenbaum_total_quality_control, ishikawa_cwqc, deming_14_points
:::
### Principles of TQM
Customer focus · total employee involvement · process-centred thinking · an integrated system · a strategic, systematic approach · continual improvement · fact-based decisions · communication.

### TQM and Six Sigma
| | TQM | Six Sigma |
|---|---|---|
| Focus | Culture, broad participation | Projects with measurable financial results |
| Structure | Quality circles, quality department | Belt infrastructure, champions, Finance validation |
| Method | PDCA, 7 basic tools | DMAIC/DFSS with advanced statistics |
| Accountability | Often diffuse | Clear project ownership and tollgates |
| Common criticism | "Programme of the month", hard to tie to results | Bureaucracy, over-emphasis on savings |

Six Sigma is often described as fixing TQM's weaknesses (diffuse accountability, few measurable results) while keeping its customer and process focus.

::: node business_process_reengineering
name: Business Process Reengineering (BPR)
type: Methodology
summary: The radical redesign of core business processes to achieve dramatic improvements, often enabled by information technology. Popularized by Hammer and Champy in the early 1990s.
aliases: BPR, reengineering, process reengineering
part_of: topic_methodologies
contrasts_with: kaizen
related: kaikaku, dfss
:::
### Key ideas
- Michael Hammer's 1990 HBR article "Reengineering Work: Don't Automate, Obliterate" and Hammer & Champy's *Reengineering the Corporation* (1993).
- Start from a clean sheet, organize around outcomes rather than tasks, and use IT to enable new ways of working.

### Track record
Hammer and Champy themselves estimated that a large share of reengineering efforts (often quoted as 50–70%) failed to achieve dramatic results. In the 1990s, "reengineering" became a euphemism for downsizing, which damaged employee trust.

### Relation to Lean Six Sigma
- BPR resembles **[[kaikaku]]** (radical improvement) and **[[dfss|DFSS]]** (redesign), as opposed to incremental [[kaizen]] and [[dmaic|DMAIC]].
- Lessons LSS took from it: involve the people who do the work, measure before and after, and do not automate a broken process. Lean first, then automate.

::: node choosing_a_methodology
name: Choosing an Improvement Approach
type: Concept
summary: A decision guide for matching the problem to the right approach: just-do-it, kaizen event, A3/PDCA, DMAIC, DFSS, 8D, TOC or reengineering.
aliases: Which methodology, project type selection, DMAIC vs kaizen vs DFSS
part_of: topic_methodologies
related: dmaic, dfss, kaizen_event, pdca, eight_d, theory_of_constraints, project_selection_criteria
:::
| Situation | Best approach | Typical duration |
|---|---|---|
| Cause **and** solution known, low risk | **Just do it** (quick win) | Days |
| Waste or flow issue in a defined area, solution can be found by a team on the spot | [[kaizen_event|Kaizen event]] | 3–5 days (+ preparation) |
| Small to medium problem, a team or individual | [[a3_report|A3]] / [[pdca|PDCA]] | 1–6 weeks |
| Existing process, measurable gap, **unknown root cause**, variation-driven | [[dmaic|DMAIC]] | 3–6 months |
| New product or process, or the existing process has hit its entitlement | [[dfss|DFSS]] ([[dmadv|DMADV]]) | 6–18 months |
| Customer complaint needing containment and corrective action | [[eight_d|8D]] | Weeks |
| System throughput limited by one resource | [[theory_of_constraints|TOC]] five focusing steps | Weeks–months |
| Process fundamentally obsolete; technology change | Reengineering / [[kaikaku]] | Months |

!!! tip "Rule of thumb"
    If you can write the solution in the charter, it is not a DMAIC project. If it needs statistics to find the cause, it is not a kaizen event.

<!-- ------------------------------------------------- quality philosophies -->
::: node deming_14_points
name: Deming's 14 Points for Management
type: Principle
summary: W. Edwards Deming's 14 principles for transforming management, published in Out of the Crisis (1982/1986). They include constancy of purpose, ending dependence on inspection, driving out fear, eliminating quotas and slogans, and continual improvement of the system.
aliases: 14 points, Deming's fourteen points
part_of: topic_quality_philosophies
developed_by: person_deming
related: deming_seven_deadly_diseases, system_of_profound_knowledge, red_bead_experiment
:::
1. **Create constancy of purpose** toward improvement of product and service, aiming to stay competitive, stay in business and provide jobs.
2. **Adopt the new philosophy.** Management must awaken to the challenge, learn its responsibilities and lead change.
3. **Cease dependence on inspection** to achieve quality; build quality into the product in the first place.
4. **End the practice of awarding business on price alone.** Minimize total cost; move toward a single supplier for any one item, in a long-term relationship of loyalty and trust.
5. **Improve constantly and forever** the system of production and service, to improve quality and productivity and thus constantly decrease costs.
6. **Institute training on the job.**
7. **Institute leadership.** The aim of supervision is to help people and machines do a better job.
8. **Drive out fear,** so that everyone can work effectively.
9. **Break down barriers between departments.** Research, design, sales and production must work as a team.
10. **Eliminate slogans, exhortations and targets** for the workforce (for example "zero defects") that ask for new levels of productivity without providing methods. Most causes of low quality belong to the system.
11. **Eliminate work standards (quotas)** on the factory floor and **management by objective / by numbers**; substitute leadership.
12. **Remove barriers to pride of workmanship** for hourly workers and for managers and engineers. This includes abolishing the annual merit rating.
13. **Institute a vigorous programme of education and self-improvement.**
14. **Put everybody to work** to accomplish the transformation. The transformation is everybody's job.

### Relevance to Lean Six Sigma
- Points 3, 5 and 9 underpin process improvement and cross-functional teams.
- Points 8 and 12 are why LSS deployments must not become tools for blame.
- Points 10 and 11 seem to conflict with Six Sigma's numeric goals. The reconciliation is that a goal must come **with a method** (a DMAIC project), not as an exhortation. Arbitrary numeric targets without a method encourage gaming of the numbers.

::: node deming_seven_deadly_diseases
name: Deming's Seven Deadly Diseases
type: Principle
summary: The seven management practices Deming considered most destructive to Western industry, including lack of constancy of purpose, short-term thinking, performance appraisal, management mobility and running a company on visible figures alone.
aliases: Seven deadly diseases
part_of: topic_quality_philosophies
developed_by: person_deming
related: deming_14_points
:::
1. Lack of **constancy of purpose**.
2. Emphasis on **short-term profits**.
3. **Evaluation by performance**, merit rating or annual review of performance.
4. **Mobility of management** (job hopping).
5. Running a company on **visible figures alone**. Deming argued the most important figures are "unknown and unknowable", such as the cost of an unhappy customer.
6. Excessive **medical costs** (specific to US industry).
7. Excessive **costs of warranty**, fuelled by lawyers who work on contingency fees.

Deming also listed "obstacles", such as hope for instant pudding, the belief that automation will transform industry, and "our problems are different".

::: node system_of_profound_knowledge
name: System of Profound Knowledge
type: Principle
summary: Deming's theory of management with four interrelated parts: appreciation for a system, knowledge about variation, theory of knowledge, and psychology.
aliases: SoPK, profound knowledge
part_of: topic_quality_philosophies
developed_by: person_deming
related: systems_thinking, variation, pdca
:::
| Component | Meaning | LSS link |
|---|---|---|
| **Appreciation for a system** | Organizations are systems with an aim; optimize the whole | [[systems_thinking]], [[value_stream_map]], [[sipoc]] |
| **Knowledge about variation** | Common vs special causes; the cost of mistaking one for the other | [[statistical_process_control|SPC]], [[tampering]] |
| **Theory of knowledge** | Management is prediction; learn by testing theories ([[pdca|PDSA]]) | Hypothesis testing, pilots, DOE |
| **Psychology** | People are motivated intrinsically; extrinsic rewards can destroy joy in work | [[motivation_techniques]], [[change_management]] |

Deming presented it in *The New Economics* (1993). He stressed that the parts cannot be separated: a manager who understands variation but not psychology will mis-use data to punish people.

::: node deming_chain_reaction
name: Deming Chain Reaction
type: Principle
summary: Deming's argument that improving quality decreases costs (less rework, fewer mistakes and delays), improves productivity, captures markets with better quality and lower price, keeps the company in business and provides jobs.
aliases: Chain reaction
part_of: topic_quality_philosophies
developed_by: person_deming
related: cost_of_quality, copq
:::
**Improve quality → costs decrease** (less rework, fewer mistakes, delays and snags; better use of machine time and materials) **→ productivity improves → capture the market with better quality and lower price → stay in business → provide jobs and more jobs.**

Deming presented this to Japanese executives in 1950 ([[event_1950_deming_japan]]). It reversed the common belief that quality costs more. The [[cost_of_quality]] and [[copq]] measure the same idea in money.

::: node juran_trilogy
name: Juran Trilogy
type: Principle
summary: Juran's framework of three managerial processes for quality: quality planning (design processes to meet needs), quality control (hold the gains, prevent sporadic spikes) and quality improvement (break through to a new level by reducing chronic waste, project by project).
aliases: Quality trilogy, Juran's trilogy, breakthrough
part_of: topic_quality_philosophies
developed_by: person_juran
related: pareto_chart, dmaic, cost_of_quality
:::
### The three processes
1. **Quality planning:** identify customers and their needs, develop product features that meet them, and design processes that can produce those features. This is the root of [[dfss|DFSS]] and [[qfd|QFD]].
2. **Quality control:** evaluate actual performance, compare it with goals and act on the difference. Fight **sporadic** spikes (special causes). This is the root of [[statistical_process_control|SPC]] and [[control_plan|control plans]].
3. **Quality improvement:** break through to a new, better level by attacking **chronic** waste, project by project. This is the root of [[dmaic|DMAIC]] projects.

### The trilogy diagram
Cost of poor quality is plotted over time. A sporadic spike is pulled back by quality control to the original "zone of quality control". Chronic waste remains, about 20% in Juran's illustration, until a quality improvement project lowers it to a **new zone of control**. Lessons learned then feed back into planning.

### Other Juran contributions
- **Pareto principle:** "the vital few and the trivial many" (later "useful many"). Juran named it after [[person_pareto|Vilfredo Pareto]]. See [[pareto_chart]].
- **Fitness for use** as a definition of quality ([[quality_definition]]).
- **Project-by-project** improvement with steering councils, which is the direct ancestor of Six Sigma project infrastructure.
- The cost of poor quality as management's language ([[copq]]).

::: node crosby_absolutes
name: Crosby's Four Absolutes of Quality
type: Principle
summary: Philip Crosby's principles: quality is conformance to requirements; the system of quality is prevention; the performance standard is zero defects; and quality is measured by the price of nonconformance.
aliases: Zero defects, four absolutes, Crosby, price of nonconformance, PONC
part_of: topic_quality_philosophies
developed_by: person_crosby
related: cost_of_quality, quality_definition
:::
1. **Definition:** quality is *conformance to requirements*, not "goodness".
2. **System:** the system of quality is *prevention*, not appraisal.
3. **Performance standard:** *zero defects* ("do it right the first time"), not "that's close enough".
4. **Measurement:** quality is measured by the *price of nonconformance* (PONC), not by indexes.

Crosby's *Quality is Free* (1979) argued that the cost of doing things wrong far exceeds the cost of prevention. He also proposed a **14-step quality improvement programme** and a **quality management maturity grid** (uncertainty → awakening → enlightenment → wisdom → certainty).

**Origin of Zero Defects:** a motivational programme at the Martin Company in the early 1960s (missile production), where Crosby worked.

**Critique:** Deming opposed zero-defect *slogans* without methods (point 10 of the [[deming_14_points]]). Crosby's prevention emphasis, however, aligns with [[poka_yoke|mistake-proofing]] and [[dfss|DFSS]].

::: node feigenbaum_total_quality_control
name: Feigenbaum's Total Quality Control
type: Principle
summary: Armand Feigenbaum's concept that quality is the responsibility of every function, from marketing and design to production and service, and must be managed as a system. He also originated the systematic cost-of-quality categories and the "hidden plant".
aliases: Total quality control, TQC, hidden plant
part_of: topic_quality_philosophies
developed_by: person_feigenbaum
related: cost_of_quality, hidden_factory, tqm
:::
- Quality is **everyone's job** across the product life cycle (marketing → engineering → purchasing → manufacturing → inspection → shipping → installation → service). It is not just the quality department's job.
- A **total quality system** with clear responsibilities and procedures. This influenced ISO 9000-style management systems.
- **Quality costs** grouped into prevention, appraisal and failure costs (see [[cost_of_quality]]). Feigenbaum showed that investing in prevention lowers total cost.
- **The hidden plant:** a large share of a plant's capacity (he estimated 15–40%) is spent reworking what was not done right the first time. See [[hidden_factory]].

His book *Total Quality Control* (1961; developed from a 1951 book) gave TQC/TQM its name.

::: node ishikawa_cwqc
name: Ishikawa's Company-Wide Quality Control
type: Principle
summary: Kaoru Ishikawa's Japanese approach to quality, which involves everyone from top management to frontline workers, uses simple statistical tools and quality circles, and puts quality before short-term profit.
aliases: CWQC, company-wide quality control, Japanese TQC
part_of: topic_quality_philosophies
developed_by: person_ishikawa
related: quality_circles, seven_basic_quality_tools, cause_effect_diagram
:::
### Principles
- Quality first, not short-term profit.
- Consumer orientation, not producer orientation.
- **The next process is your customer.** This broke down departmental barriers ([[customer]]).
- Use **facts and data** to make presentations; use statistical methods.
- Respect for humanity as a management philosophy (full participation).
- Cross-functional management.

### Tools and structures
The [[seven_basic_quality_tools]], including Ishikawa's own [[cause_effect_diagram|cause-and-effect diagram]]; [[quality_circles|QC circles]]; and the education of everyone in quality.

Ishikawa believed most quality problems could be solved by frontline people using simple tools. Advanced statistics (which became Six Sigma's speciality) are needed only for the remaining minority.

::: node quality_circles
name: Quality Circles
type: Concept
summary: Small groups of frontline employees from the same work area who meet regularly and voluntarily to identify, analyze and solve work-related problems with simple quality tools. They began in Japan in 1962.
aliases: QC circles, quality control circles
part_of: topic_quality_philosophies
developed_by: person_ishikawa, org_juse
related: ishikawa_cwqc, kaizen, team_types
:::
- **Origin:** Japan, 1962, promoted by [[person_ishikawa|Ishikawa]] and [[org_juse|JUSE]] through the magazine *Gemba-to-QC* (QC for the foreman). See [[event_1962_quality_circles]].
- **Structure:** 5–10 volunteers plus a leader (often a supervisor) and a facilitator. They meet about an hour a week and use the [[seven_basic_quality_tools]] and PDCA.
- **Spread:** popular in the US and Europe in the late 1970s–80s, but many Western programmes faded because management treated them as a side activity without authority, resources or follow-through.
- **Legacy:** daily [[kaizen]], suggestion systems, and the idea that frontline workers are problem solvers. Six Sigma's project teams are a more structured, management-sponsored descendant.

<!-- ---------------------------------------------------------- toolkits -->
::: node seven_basic_quality_tools
name: Seven Basic Quality Tools
type: Concept
summary: Ishikawa's set of simple graphical tools for analyzing quality problems: cause-and-effect diagram, check sheet, control chart, histogram, Pareto chart, scatter diagram, and flowchart or stratification.
aliases: 7 QC tools, seven QC tools, 7 basic tools, B7
part_of: topic_quality_toolkits
developed_by: person_ishikawa
related: seven_mp_tools, ishikawa_cwqc
:::
| Tool | Question it answers | DMAIC phase |
|---|---|---|
| [[cause_effect_diagram|Cause-and-effect (fishbone)]] | What could be causing the problem? | Analyze |
| [[check_sheet|Check sheet]] | How often does each event happen, and where and when? | Measure |
| [[control_chart|Control chart]] | Is the process stable over time? | Measure, Control |
| [[histogram|Histogram]] | What is the shape and spread of the data? | Measure |
| [[pareto_chart|Pareto chart]] | Which few categories cause most of the problem? | Define, Measure, Analyze |
| [[scatter_diagram|Scatter diagram]] | Are two variables related? | Analyze |
| [[flowchart|Flowchart]] / [[stratification|stratification]] | How does the process work? Do subgroups differ? | Measure, Analyze |

Lists vary: some versions use stratification and others the flowchart or "graphs". Ishikawa is often quoted as saying that the large majority of workplace quality problems (the oft-repeated figure is 95%) can be solved with these tools.

::: node seven_mp_tools
name: Seven Management & Planning Tools
type: Concept
summary: The "new seven QC tools" for organizing verbal data and planning complex work: affinity diagram, interrelationship digraph, tree diagram, prioritization matrix, matrix diagram, process decision program chart and activity network diagram.
aliases: 7 M&P tools, new seven QC tools, seven new tools, N7
part_of: topic_quality_toolkits
related: seven_basic_quality_tools, topic_mp_tools
:::
| Tool | Purpose |
|---|---|
| [[affinity_diagram]] | Organize many ideas or verbal data into natural groups |
| [[interrelationship_digraph]] | Find cause-and-effect drivers among complex issues |
| [[tree_diagram]] | Break a goal down into increasing detail (e.g. CTQ tree, WBS) |
| [[prioritization_matrix]] | Rank options against weighted criteria |
| [[matrix_diagram]] | Show relationships between two or more sets of items (L, T, Y, X, C shapes) |
| [[pdpc|Process decision program chart (PDPC)]] | Anticipate what could go wrong in a plan, and countermeasures |
| [[activity_network_diagram]] | Schedule tasks and find the critical path |

Developed by a JUSE committee in the 1970s and published by Shigeru Mizuno (Japanese edition 1979). They spread in the West via GOAL/QPC in the 1980s. Typical flow: affinity (organize) → interrelationship digraph (find drivers) → tree (plan) → prioritization/matrix (choose and assign) → PDPC (risk-proof) → activity network (schedule).

::: node stratification
name: Stratification
type: Tool
summary: Separating data into meaningful subgroups (strata), such as by machine, shift, operator, supplier, product or location, to reveal differences and patterns that the aggregated data hide.
aliases: Data stratification, slicing the data, disaggregation
part_of: topic_quality_toolkits
phase: Measure, Analyze
related: pareto_chart, box_plot, multi_vari_analysis, check_sheet
illustrates: correlation_vs_causation
:::
### How to stratify
1. Plan the stratification **before collecting data**: record the potential stratifying factors (who, what, where, when, which) in the [[data_collection_plan]] and on the [[check_sheet]].
2. Plot the data by stratum: side-by-side [[box_plot|box plots]], stratified [[pareto_chart|Pareto charts]], colour-coded [[scatter_diagram|scatter plots]], [[multi_vari_analysis|multi-vari charts]].
3. Look for strata that differ in centre, spread or shape. Confirm with [[hypothesis_testing|hypothesis tests]] ([[one_way_anova|ANOVA]], [[chi_square_test_of_independence|χ²]]).

### Simpson's paradox: why stratification matters
Aggregated data can show the **opposite** of what is true within every stratum.

**Real example: UC Berkeley graduate admissions, fall 1973** (Bickel, Hammel & O'Connell, *Science*, 1975).
- Overall, men were admitted at a noticeably higher rate (about 44%) than women (about 35%), which suggested bias.
- Stratified by department, most departments showed no significant bias against women, and several favoured women.
- The aggregate gap arose because women applied more often to highly competitive departments with low admission rates for everyone. The department was a *lurking variable*.

### Manufacturing example
The overall scrap rate is 3%, but a check sheet stratified by machine shows Machine C at 9% and the others at 1.5%. The project scope narrows immediately.

!!! tip "Black Belt insight"
    Before running sophisticated statistics, ask: *"Did we stratify by every factor we recorded?"* Many root causes are found right here.
