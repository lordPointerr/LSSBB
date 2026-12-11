<!-- domain: measure -->
# Measure Phase: flow, process analysis, yield and data

<!-- ------------------------------------------------------ flow metrics -->
::: node cycle_time
name: Cycle Time
type: Metric
summary: The time between completions of consecutive units at a process step, or the time to complete one unit there (definitions vary). Compared with takt time to see whether a step can keep pace with demand. Always define it operationally.
aliases: C/T, cycle time, processing time, operator cycle time
part_of: topic_process_flow_metrics
phase: Measure, Analyze, Improve
contrasts_with: takt_time, lead_time
related: time_study, line_balancing, littles_law
bok: ASQ CSSBB V.A.1 · IASSC 1.2
:::
### Several meanings exist, so define which one you use
| Usage | Definition | Typical context |
|---|---|---|
| **Lean / VSM (Rother & Shook)** | How often a unit is completed by a process step, as timed by observation | Value stream maps, line balancing |
| **Operator / machine cycle time** | Time for one operator or machine to complete all its work elements for one unit | Standard work, yamazumi |
| **Transactional / "end-to-end cycle time"** | Total elapsed time from start to finish of an item (really the flow or [[lead_time|lead time]]) | Service and office processes |

### Rules
- To meet demand, each step's cycle time must be ≤ [[takt_time|takt time]], with some margin for variation.
- The **slowest step's** cycle time sets the line's maximum output: the bottleneck ([[constraint_bottleneck]]).
- Measure several cycles ([[time_study]]) and report the variation (mean and range or σ), not just one value.

**Example:** in a 4-station line, the measured average cycle times are 38, 52, 41 and 35 s, and takt is 45 s. Station 2 (52 s) cannot meet demand and is the bottleneck. Rebalance its work elements ([[line_balancing]]) or reduce them (kaizen).

::: node lead_time
name: Lead Time
type: Metric
summary: The total elapsed time for one unit or request to move through the entire process, from customer order (or start) to delivery (or finish), including all waiting. Customers experience lead time, not processing time.
aliases: Throughput time, flow time, production lead time, order-to-delivery time, turnaround time
part_of: topic_process_flow_metrics
phase: Measure, Analyze, Control
related: littles_law, process_cycle_efficiency, value_stream_map, wip
bok: ASQ CSSBB V.A.1
:::
- **Customer lead time:** order placed → order received.
- **Production lead time (VSM):** sum of the waiting times at each inventory point (inventory ÷ daily demand, in days) plus the processing times.
- In most processes, **waiting dominates**: value-added time is often a small fraction of lead time ([[process_cycle_efficiency]]).
- Lead time is linked to WIP by [[littles_law|Little's Law]]: lead time = WIP ÷ throughput. Reducing WIP and batch sizes is the fastest way to cut lead time.

**Example (VSM):** raw-material stock 5 days, WIP before welding 2 days, WIP before paint 1.5 days, finished goods 4 days. Processing times total 6 minutes. Production lead time ≈ 12.5 days, with 6 minutes of value-added time.

::: node takt_time
name: Takt Time
type: Metric
summary: The pace of customer demand: available production time divided by customer demand for that period. It sets the rhythm at which each step must produce to match demand. Takt is a demand rate, not a measure of how fast the process is.
aliases: Takt, tact time, takt rate
part_of: topic_process_flow_metrics
phase: Measure, Improve
contrasts_with: cycle_time
related: line_balancing, heijunka, pacemaker_process, continuous_flow
bok: ASQ CSSBB V.A.1 · IASSC 1.4
:::
```formula
Takt time = Net available working time per period ÷ Customer demand per period
```
*Takt* is German for beat or pulse, as in a conductor's baton.

### Example
Two 8-hour shifts, each with a 30-minute lunch and two 10-minute breaks, and a demand of 1,200 units per day:

- available time = 2 × (480 − 30 − 20) = 860 min = 51,600 s;
- **takt = 51,600 ÷ 1,200 = 43 s per unit**.

### Using takt
- Each step's [[cycle_time|cycle time]] should be ≤ takt.
- Minimum number of operators = total work content ÷ takt (round up). For example, 300 s of work ÷ 43 s = 6.98, so **7 operators** ([[line_balancing]]).
- Takt changes when demand changes. Rebalance the line, rather than producing to a fixed rate and building inventory.
- **Planned cycle time** (some companies) = takt × uptime factor, to allow for losses.

Takt applies to services too. A call centre receiving 480 calls in an 8-hour day has a takt of 60 s per call, which drives staffing.

::: node throughput
name: Throughput
type: Metric
summary: The rate at which a process produces finished output (units per hour or day). The bottleneck step limits it, and only output that is sold counts as throughput in the Theory of Constraints.
aliases: Output rate, production rate, capacity
part_of: topic_process_flow_metrics
phase: Measure, Analyze
related: littles_law, constraint_bottleneck, throughput_accounting
:::
- **Throughput rate** ≈ 1 ÷ bottleneck cycle time (for a balanced, continuously running line).
- **Capacity** is the maximum possible throughput. **Utilization** is actual throughput ÷ capacity.
- In [[throughput_accounting|TOC]], throughput is the rate at which the system generates *money through sales* (revenue minus truly variable costs). Producing inventory nobody buys is not throughput.
- Raising the throughput of a non-bottleneck step does not raise system throughput ([[theory_of_constraints]]).

::: node wip
name: Work in Process (WIP)
type: Metric
summary: The number of units (or requests) that have entered the process but not yet left it, whether being worked on or waiting. Excess WIP is inventory waste and, by Little's Law, directly lengthens lead time.
aliases: WIP, work in progress, in-process inventory
part_of: topic_process_flow_metrics
phase: Measure, Improve, Control
related: littles_law, wiq, waste_inventory, conwip, kanban
bok: ASQ CSSBB V.A.1
:::
**Measure it** by counting the units in the process at several random times (snapshots), or by computing it from arrival and departure logs.

**Why WIP hurts:** longer lead time, cash tied up, hidden defects (found late, in large batches), space, handling, and slow feedback loops.

**Control it** with WIP limits: [[kanban]], [[conwip]], [[fifo_lane|FIFO lanes]] with maximum quantities, and smaller batches ([[batch_size_reduction]]).

::: node wiq
name: Work in Queue (WIQ)
type: Metric
summary: The portion of WIP that is waiting (not being actively worked on) in queues before process steps. Queue time is usually the largest component of lead time.
aliases: WIQ, queue, work in queue, backlog
part_of: topic_process_flow_metrics
phase: Measure, Analyze
is_a: wip
related: littles_law, waste_waiting
:::
```formula
Queue time at a step ≈ WIQ at that step ÷ throughput of that step   (Little's Law applied locally)
```
**Example:** 90 loan applications wait for underwriting, and underwriting completes 30 per day, so the queue time is about 3 days, while the touch time is about 40 minutes. Attacking the queue (with leveled arrivals, cross-trained staff and smaller batches) shortens lead time far more than speeding up the underwriting itself.

High utilization makes queues explode. Queueing theory shows waiting time grows sharply as utilization approaches 100% (see the computed example in [[littles_law]]).

::: node touch_time
name: Touch Time
type: Metric
summary: The time during which a unit is actually being worked on (touched) by a person or machine, as opposed to waiting, moving or being stored. It includes both value-added and non-value-added work.
aliases: Hands-on time, processing time, work content
part_of: topic_process_flow_metrics
phase: Measure
related: process_cycle_efficiency, value_added_vs_nva, lead_time
:::
Touch time ⊇ value-added time. For example, a technician spends 25 minutes on a repair order: 15 minutes of value-added diagnosis and repair, and 10 minutes searching for parts and re-entering data (NVA work). Lead time is 3 days, so touch time is under 1% of lead time.

::: node process_cycle_efficiency
name: Process Cycle Efficiency (PCE)
type: Metric
summary: The ratio of value-added time to total lead time, showing how much of the time a unit spends in the process actually adds value. Unimproved processes often score well under 10%.
aliases: PCE, value-added ratio, flow efficiency
part_of: topic_process_flow_metrics
phase: Measure, Control
uses: lead_time, touch_time
related: value_added_vs_nva, value_stream_map
bok: ASQ CSSBB V.A.1
requires: value_added_vs_nva, lead_time
:::
```formula
PCE = Value-added time ÷ Total lead time × 100%
```
**Example:** a purchase-requisition process has a lead time of 10 working days (4,800 working minutes) and 45 minutes of value-added work, so PCE = 45 ÷ 4,800 ≈ **0.9%**. Doubling the speed of the value-added work would barely change the lead time. Removing queues, approvals and handoffs would.

Lean practitioners commonly treat a PCE above about 25% as excellent for many processes. Very high PCE is rare, except in continuous flow.

::: node littles_law
name: Little's Law
type: Concept
summary: In a stable system, average WIP = average throughput × average lead time (L = λW), so lead time = WIP ÷ throughput. It shows that reducing WIP shortens lead time without anyone working faster.
aliases: Little's law, L = λW, WIP = TH × CT
part_of: topic_process_flow_metrics
phase: Measure, Analyze, Improve
uses: wip, throughput, lead_time
related: process_cycle_efficiency, conwip, kanban
bok: ASQ CSSBB V.A.1
requires: wip, throughput, lead_time
:::
```formula
L = λ × W        WIP = Throughput × Lead time        Lead time = WIP ÷ Throughput
```
Proved by John D. C. Little (1961). It holds for long-run averages in a stable system (arrivals ≈ departures), regardless of the arrival or service distributions, as long as the units are consistent.

### Examples
- An insurance claims department holds 120 claims in process and closes 30 per day, so the average lead time is **4 days**. Capping WIP at 60 (same throughput) gives about 2 days.
- In a hospital ED with an average of 45 patients present and 15 patients discharged per hour, the average length of stay is **3 hours**.

### Why utilization matters
Little's Law relates averages. Queueing theory adds that waiting time rises sharply as utilization approaches 100%. Kingman's approximation for a single server:

```formula
Wq ≈ ( ρ / (1 − ρ) ) × ( (Ca² + Cs²) / 2 ) × ts
```
where ρ is utilization, Ca and Cs are the coefficients of variation of inter-arrival and service times, and ts is the mean service time. Lean (lower ρ, buffers at the constraint) and Six Sigma (lower Ca and Cs) both shrink queues.

{{example:littles_law_example}}

<!-- ------------------------------------------------- process analysis -->
::: node process_mapping
name: Process Mapping
type: Tool
summary: Creating visual representations of how work actually flows (steps, decisions, handoffs, delays, rework loops) at the right level of detail, to understand, analyze and redesign a process. Formats include SIPOC, flowcharts, swimlanes, VSM and spaghetti diagrams.
aliases: Process map, as-is map, to-be map, current state map
part_of: topic_process_analysis
phase: Measure, Analyze, Improve
uses: flowchart, swimlane_map, gemba_walk
related: sipoc, value_stream_map, spaghetti_diagram, value_added_vs_nva
bok: ASQ CSSBB V.A.2 · IASSC 2.1
:::
### Three versions of the process
1. **What you think it is** (the procedure manual).
2. **What it actually is** (observed at the gemba). Map this one.
3. **What it should be** (future state).

### How to map well
- Walk the process ([[gemba_walk]]) with the people who do the work, following one item from start to end.
- Use sticky notes on brown paper first; digitize later.
- Capture times, delays, rework loops, decisions, handoffs, systems and information flows.
- Analyze it: mark each step VA / NVA / BVA ([[value_added_vs_nva]]), and note handoffs (error-prone), queues (waiting), loops (hidden factory) and redundant approvals.

### Choosing the map
| Need | Map |
|---|---|
| Scope and boundaries | [[sipoc|SIPOC]] |
| Sequence and decisions | [[flowchart|Flowchart]] |
| Who does what, handoffs | [[swimlane_map|Swimlane]] |
| Flow, inventory, lead time, information flow | [[value_stream_map|Value stream map]] |
| Physical movement | [[spaghetti_diagram|Spaghetti diagram]] |

::: node flowchart
name: Flowchart
type: Tool
summary: A diagram using standard symbols (oval start/end, rectangle activity, diamond decision, parallelogram input/output, arrows for flow) to show the sequence of steps and decisions in a process. It is one of the seven basic quality tools.
aliases: Process flowchart, flow diagram, flow process chart
part_of: topic_process_analysis
phase: Measure, Analyze
is_a: process_mapping
related: swimlane_map, seven_basic_quality_tools
:::
### Standard symbols
| Symbol | Meaning |
|---|---|
| Oval | Start / end |
| Rectangle | Process step / activity |
| Diamond | Decision (yes/no branches) |
| Parallelogram | Input / output (data) |
| Document shape | Document or report |
| D-shape | Delay |
| Cylinder | Database / storage |
| Arrow | Flow direction |

**Flow process chart (ASME / Gilbreth symbols):** ○ operation · ⇨ transport · □ inspection · D delay · ▽ storage. This is useful for classifying steps as value-adding (operations) or waste (transport, delay, storage, inspection).

**Tip:** every decision diamond, rework loop and inspection box is a hint of variation or risk worth investigating.

::: node swimlane_map
name: Swimlane Map (Cross-Functional Flowchart)
type: Tool
summary: A flowchart divided into horizontal or vertical lanes, one per role, department or system, so that it shows who performs each step and makes every handoff between functions visible.
aliases: Swim lane diagram, deployment flowchart, cross-functional map, Rummler-Brache diagram
part_of: topic_process_analysis
phase: Measure, Analyze
is_a: process_mapping
related: flowchart, value_stream_map
:::
**Why it is powerful:** errors and delays concentrate at **handoffs** (information lost, queues, unclear ownership). Swimlanes make every lane crossing visible. Count them, and target the ones that cause rework.

**Example (customer refund):** lanes for Customer, Call centre, Returns warehouse, Finance and the ERP system. The map shows 9 handoffs, 2 approval loops and a 4-day wait in the Finance lane for a weekly batch run, which is a clear improvement target.

::: node spaghetti_diagram
name: Spaghetti Diagram
type: Tool
summary: A drawing on a facility layout that traces the actual path travelled by a person, product or document during a process. It reveals excessive motion and transportation, and supports layout redesign.
aliases: Spaghetti chart, physical process flow, walking diagram
part_of: topic_process_analysis
phase: Measure, Analyze, Improve
reduces: waste_motion, waste_transportation
related: gemba_walk, cellular_manufacturing
:::
### How to make one
1. Get a scaled floor plan.
2. Follow the person or item during real work and draw every movement as a continuous line.
3. Count trips and measure distance (pedometer or scale).
4. Analyze crossings, long trips and frequently visited locations, then redesign the layout (cells, point-of-use storage) and redraw.

**Example (hospital ward, illustrative):** a nurse covered about 8 km in a 12-hour shift, much of it walking between the medication room, the supply room and patient rooms. Decentralized supply carts at point of use and a closer medication station cut the walking substantially and gave more time with patients. The exact gain depends on the layout, so measure before and after.

::: node gemba_walk
name: Gemba Walk
type: Tool
summary: Going to the actual place where work is done (the gemba) to observe the process, ask questions, understand problems first-hand and show respect for the people doing the work. It is a core habit of Lean leaders and Black Belts.
aliases: Gemba, genba, go see, management by walking around, Ohno circle
part_of: topic_process_analysis
phase: Measure, Analyze, Control
uses: genchi_genbutsu
related: process_mapping, leader_standard_work, value_stream_map
bok: ASQ CSSBB V.A.2
:::
### Principles
- **Go see, ask why, show respect.** The purpose is to learn, not to inspect or blame.
- Follow the work (a product, an order, a patient), not the org chart.
- Observe before you talk. Taiichi Ohno reportedly had new engineers stand in a chalk circle on the floor for hours until they saw the waste (the "Ohno circle").
- Ask open questions: "What makes this step hard?", "What do you do when this happens?", "How do you know you did it right?"

### Typical walk checklist
Is the standard visible and followed? Where does work wait? Are there workarounds? Is there rework? Can you tell at a glance whether the process is on track? What do the people doing the work think the biggest problem is?

### Pitfalls
"Executive tours" that interrupt work; giving solutions on the spot; never following up on what was learned.

::: node work_instructions
name: Work Instructions
type: Tool
summary: Detailed, step-by-step documents (ideally visual) describing how to perform a specific task, including key points for quality and safety and the reasons for them. They are more detailed than procedures (SOPs), which describe what is done and by whom.
aliases: Work instruction, job aid, one-point lesson, job breakdown sheet
part_of: topic_process_analysis
phase: Measure, Improve, Control
related: standard_work, process_documentation, twi
bok: ASQ CSSBB V.A.2, VIII.D.3
:::
### Hierarchy of documents
Policy (why) → procedure / SOP (what, who, when) → **work instruction** (how, step by step) → forms and records (evidence).

### Good work instructions
- One task per instruction, written with the operators.
- Numbered **major steps**, **key points** (quality, safety, "knack") and **reasons**. This is TWI job breakdown logic ([[twi]]).
- Photos and diagrams over text, at the point of use.
- Controlled versions, with a reviewed and approved date.

**One-point lesson (OPL):** a single-page visual instruction on one specific point (for example how to check the torque of a bolt). Widely used in TPM.

**In Measure:** existing work instructions show how the process *should* run; compare them with the gemba to find gaps. **In Control:** updated instructions lock in the improvement.

::: node time_study
name: Time Study (Time Observation)
type: Tool
summary: Directly observing and timing repeated cycles of a task, broken into work elements, to establish actual cycle times and their variation, identify waste and set standard times for line balancing and standard work.
aliases: Time observation, stopwatch study, work measurement, work sampling
part_of: topic_process_analysis
phase: Measure
related: cycle_time, standard_work, yamazumi_chart, line_balancing
:::
### Procedure (Lean time observation)
1. Explain the purpose to the operator. You are studying the process, not judging the person.
2. Break the job into **work elements** with clear start and stop points.
3. Time 10 or more cycles (or video them). Record each element's time.
4. Note abnormalities (waiting for material, a fault) separately.
5. For each element, examine the **variation** (range) and the lowest repeatable time. Large variation points to an unstable method.
6. Summarize the cycle time (mean and range) and compare it with takt.

### Industrial engineering standard time
```formula
Normal time = Observed time × Performance rating
Standard time = Normal time × (1 + Allowances)   (personal, fatigue, delay)
```
**Work sampling** (random observations of what people are doing) estimates the proportions of time spent in each activity, without continuous timing.

**Hawthorne effect:** people may work differently when observed. Observe long enough, and explain the purpose.

<!-- ----------------------------------------------------------- yields -->
::: node dpu
name: Defects per Unit (DPU)
type: Metric
summary: Average number of defects per unit produced, DPU = total defects ÷ total units. With Poisson-distributed defects, the probability of a defect-free unit is Y = e^(−DPU).
aliases: DPU, defects per unit, Poisson yield
part_of: topic_yield_metrics
phase: Measure, Control
measures: defect
related: dpo, dpmo, rolled_throughput_yield, u_chart, poisson_distribution
bok: IASSC 1.2
:::
```formula
DPU = Total defects ÷ Total units
Y (probability of zero defects) = e^(−DPU)          (Poisson assumption)
```
**Example:** inspection of 500 assembled boards finds 125 defects, so DPU = 0.25 and Y = e^(−0.25) = **0.779**. Only about 78% of boards are expected to be completely defect-free, even though "only" 0.25 defects per board were found.

DPU is additive across steps, so total DPU = Σ DPU of each step, and RTY ≈ e^(−total DPU). Chart DPU over time with a [[u_chart|u chart]].

::: node dpo
name: Defects per Opportunity (DPO)
type: Metric
summary: The proportion of defect opportunities that resulted in a defect, DPO = defects ÷ (units × opportunities per unit). It normalizes for product complexity.
aliases: DPO
part_of: topic_yield_metrics
phase: Measure
uses: opportunity
precedes: dpmo
requires: defect, opportunity
:::
```formula
DPO = D ÷ (U × O)
```
**Example:** 125 defects on 500 boards with 40 solder-joint opportunities each gives DPO = 125 ÷ 20,000 = **0.00625**.

::: node dpmo
name: Defects per Million Opportunities (DPMO)
type: Metric
summary: Defects per opportunity scaled to one million, DPMO = DPO × 1,000,000. It is the standard Six Sigma measure for comparing processes of different complexity and converting performance to a sigma level (3.4 DPMO = 6σ).
aliases: DPMO, PPM opportunities, defects per million
part_of: topic_yield_metrics
phase: Measure, Control
uses: dpo, opportunity
related: sigma_level, sigma_conversion_table
bok: IASSC 1.2 · ASQ CSSBB V.F
requires: dpo
:::
```formula
DPMO = D ÷ (U × O) × 10⁶
```
**Example:** the boards above: DPMO = 0.00625 × 10⁶ = **6,250**, roughly a **4.0σ** process (6,210 DPMO = 4σ).

**DPMO vs PPM:** PPM usually refers to defective *units* per million. DPMO refers to defects per million *opportunities*. They are equal only if each unit has one opportunity.

::: node first_pass_yield
name: First Pass Yield (FPY)
type: Metric
summary: The fraction of units that pass a process step correctly the first time, without rework, repair or scrap. Unlike final yield, it exposes the hidden factory of rework.
aliases: FPY, first time yield, first time right, FTY, throughput yield
part_of: topic_yield_metrics
phase: Measure, Control
contrasts_with: rolled_throughput_yield
related: hidden_factory, defective, dpu
bok: IASSC 1.2
:::
```formula
FPY = Units passing first time (no rework, no scrap) ÷ Units entering the step
Final yield = Units eventually shipped ÷ Units started   (includes reworked units)
```
**Example:** 1,000 units enter a step. 880 pass first time, 100 are reworked and pass, 20 are scrapped. FPY = 88%. Final yield = 98%. The 10-point gap is the [[hidden_factory]].

::: node rolled_throughput_yield
name: Rolled Throughput Yield (RTY)
type: Metric
summary: The probability that a unit passes through all process steps defect-free the first time, calculated as the product of the first-pass yields of each step (or e^(−total DPU)). It reveals how quality losses compound across a process.
aliases: RTY, rolled yield, rolled first-pass yield
part_of: topic_yield_metrics
phase: Measure, Control
uses: first_pass_yield, dpu
related: hidden_factory, normalized_yield, sigma_level
bok: IASSC 1.2 · ASQ CSSBB V.A
requires: first_pass_yield, dpu
:::
```formula
RTY = FPY₁ × FPY₂ × … × FPYₙ        ≈ e^(−Σ DPUᵢ)
```
**Why it matters:** ten steps each with a 95% FPY give RTY = 0.95¹⁰ = **59.9%**. Four in ten units need rework somewhere, even though every step "looks" good. Complex processes need very high step yields, which is the core argument for Six Sigma quality at each step.

{{example:dpmo_rty}}

::: node normalized_yield
name: Normalized Yield
type: Metric
summary: The average first-pass yield per step that would produce the observed rolled throughput yield, Y_norm = RTY^(1/n). It is used to compare processes with different numbers of steps.
aliases: Normalized yield, geometric mean yield
part_of: topic_yield_metrics
uses: rolled_throughput_yield
phase: Measure, Control
:::
```formula
Y_norm = RTY^(1/n)
```
**Example:** RTY = 0.755 over n = 4 steps gives Y_norm = 0.755^0.25 = **0.932**. The equivalent DPU per step is −ln(0.932) ≈ 0.070, about 3.0σ using Z = Φ⁻¹(Y_norm) + 1.5 = 1.49 + 1.5. This lets a 4-step process be compared fairly with a 12-step process.

::: node sigma_conversion_table
name: Sigma Conversion Table (DPMO ↔ σ)
type: Tool
summary: A lookup table converting DPMO, yield or defect rate into the sigma level (with the conventional 1.5σ shift) and back.
aliases: Sigma table, DPMO to sigma, sigma calculator
part_of: topic_yield_metrics
uses: standard_normal_z, sigma_shift
related: sigma_level, dpmo
phase: Measure, Control
:::
Conversion formulas:

```formula
Sigma level = Φ⁻¹(1 − DPMO/10⁶) + 1.5          DPMO = (1 − Φ(σ − 1.5)) × 10⁶
```

{{example:sigma_table}}

<!-- ------------------------------------------------------------- data -->
::: node data_types
name: Data Types (Continuous vs Discrete)
type: Concept
summary: The classification of data that drives tool selection, sample size and analysis. Continuous (variables) data are measured on a scale; discrete (attribute) data are counts or categories (binary, count, nominal, ordinal).
aliases: Types of data, variables vs attribute data, quantitative vs qualitative data
part_of: topic_data_collection
phase: Measure
related: continuous_data, discrete_data, measurement_scales, control_chart_selection, test_selection_roadmap
bok: ASQ CSSBB V.B.1 · IASSC 2.2
:::
| Type | Examples | Typical distribution | Charts / tests |
|---|---|---|---|
| **Continuous (variables)** | Time, length, weight, temperature, cost | Normal, lognormal, Weibull… | Histogram, I-MR / X̄-R, t-test, ANOVA, regression |
| **Discrete: binary** | Pass/fail, on time/late | Binomial | p / np chart, proportion tests, logistic regression |
| **Discrete: count** | Defects per unit, calls per hour | Poisson | c / u chart, Poisson rate test |
| **Discrete: nominal (categorical)** | Defect type, supplier, shift | Multinomial | Pareto, χ² test |
| **Discrete: ordinal** | Ratings 1–5, severity classes | – | Nonparametric tests, Kappa / Kendall |

### Why it matters
- Continuous data carry **more information**, so smaller samples are needed and capability can be estimated directly.
- To estimate a 1% defect rate within ±0.5% (95% confidence) you need about **1,520 units**. A continuous measurement of the same characteristic can estimate capability from about 50–100 measurements.
- **Prefer continuous data** whenever possible: record the actual time, not just "late / on time".

::: node continuous_data
name: Continuous (Variables) Data
type: Concept
summary: Data measured on a continuous scale, where any value within a range is possible (limited only by the resolution of the gauge), such as time, length, weight, temperature or pressure.
aliases: Variables data, measurement data, quantitative continuous
part_of: topic_data_collection
is_a: data_types
contrasts_with: discrete_data
related: normal_distribution, imr_chart, xbar_r_chart
:::
Continuous data support the full statistical toolkit: [[mean]] and [[standard_deviation]], [[normal_distribution|normal]] models, [[process_capability|capability indices]], [[two_sample_t_test|t-tests]], [[one_way_anova|ANOVA]], [[simple_linear_regression|regression]], [[design_of_experiments|DOE]] and [[xbar_r_chart|variables control charts]]. Measurement **resolution** must be good enough (at least 1/10 of the tolerance or process spread; see [[resolution_discrimination]]). Otherwise continuous data effectively become discrete.

::: node discrete_data
name: Discrete (Attribute) Data
type: Concept
summary: Data that are counted or classified rather than measured: binary outcomes (pass/fail), counts of defects or events, and nominal or ordinal categories.
aliases: Attribute data, count data, categorical data, binary data
part_of: topic_data_collection
is_a: data_types
contrasts_with: continuous_data
related: binomial_distribution, poisson_distribution, p_chart, c_chart, chi_square_test_of_independence
:::
- **Binary / proportion data** follow the [[binomial_distribution]]. Chart them with [[p_chart|p]] or [[np_chart|np]] charts; test with [[one_proportion_test|proportion tests]].
- **Count data** follow the [[poisson_distribution]]. Chart them with [[c_chart|c]] or [[u_chart|u]] charts.
- **Categorical data** are analyzed with [[pareto_chart|Pareto charts]] and [[chi_square_test_of_independence|χ² tests]].
- They need **larger samples** because each observation carries little information, and they cannot show how close a unit was to failing.
- Attribute measurement systems must be validated with [[attribute_agreement_analysis]].

::: node measurement_scales
name: Measurement Scales (NOIR)
type: Concept
summary: Stevens' four levels of measurement (nominal, ordinal, interval and ratio) that determine which statistics and operations are meaningful for a variable.
aliases: Levels of measurement, nominal ordinal interval ratio, NOIR
part_of: topic_data_collection
related: data_types, survey_design, nonparametric_tests
bok: ASQ CSSBB V.B.1
:::
| Scale | Properties | Examples | Meaningful statistics |
|---|---|---|---|
| **Nominal** | Categories, no order | Defect type, colour, supplier | Counts, mode, χ² |
| **Ordinal** | Ordered categories, unequal intervals | Satisfaction 1–5, severity rank, finishing position | Median, percentiles, rank tests, Spearman |
| **Interval** | Equal intervals, no true zero | °C / °F temperature, calendar dates | Mean, SD, t-tests (ratios meaningless: 20 °C is not "twice" 10 °C) |
| **Ratio** | Equal intervals and true zero | Length, weight, time, cost, kelvin | All statistics, including ratios and CV |

S. S. Stevens proposed the scheme in 1946. **Likert data debate:** a single Likert item is ordinal (use the median and nonparametric tests). Sums of many items are often treated as interval in practice.

::: node operational_definition
name: Operational Definition
type: Concept
summary: A precise, unambiguous description of what to measure and how: the characteristic, the measurement method or test, and the decision criteria. It ensures that different people measuring the same thing get the same result.
aliases: Operational definitions, metric definition
part_of: topic_data_collection
phase: Define, Measure
related: data_collection_plan, ctq, attribute_agreement_analysis, case_mars_climate_orbiter
bok: ASQ CSSBB V.B
:::
Deming: an operational definition puts communicable meaning into a concept. It has three parts: (1) a **criterion** to apply, (2) a **test** of compliance, and (3) a **decision** (yes/no, or a value).

### Example: "on-time delivery"
- *Vague:* "delivered on time".
- *Operational:* "An order line is on time if the full quantity is recorded as received in the customer's receiving system on or before the customer-requested date (local time). Partial shipments count as late. Customer-requested changes reset the date only if confirmed in writing. Source: EDI 861 receipt timestamp, extracted weekly."

### Why it matters
Different definitions produce different numbers, false improvements and arguments. Many "improvements" disappear when the definition is clarified. Units matter too: the [[case_mars_climate_orbiter|Mars Climate Orbiter]] was lost partly because one team's software produced data in imperial units when metric units were expected.

::: node data_collection_plan
name: Data Collection Plan
type: Tool
summary: A plan specifying, for each metric and potential X, the operational definition, data type, measurement method, sample size and frequency, stratification factors, who collects it, how it is recorded and how it will be analyzed.
aliases: Data plan, measurement plan
part_of: topic_data_collection
phase: Measure
uses: operational_definition, sampling_methods, check_sheet
related: stratification, measurement_system_analysis, sample_size_determination
bok: ASQ CSSBB V.B.2
:::
### Template
| Metric / X | Operational definition | Type | Measurement method | Sample & frequency | Stratify by | Who | Record in | Use |
|---|---|---|---|---|---|---|---|---|
| Y: Invoice error | ≥1 field ≠ PO (6 CTQ fields) | Binary | Audit vs PO in ERP | 50 invoices/day, random, 4 weeks | Customer, clerk, product, day | 2 trained auditors | Check sheet → Excel | Baseline p, Pareto, p chart |
| X: PO received complete? | All 6 fields present on PO | Binary | Check PO at entry | All POs, 4 weeks | Customer, channel | Order entry | Same sheet | χ² vs error |
| X: Entry time | Minutes from PO receipt to entry | Continuous | System timestamps | All | Clerk, hour | IT extract | Database | Regression |

### Steps
1. Clarify the questions the data must answer (what will you do with it?).
2. Define each metric operationally; decide the stratification factors **now**.
3. Choose the sampling ([[sampling_methods]]) and the sample size ([[sample_size_determination]]).
4. Validate the measurement system ([[measurement_system_analysis|MSA]]).
5. Train the collectors, pilot the plan, fix problems.
6. Collect, monitor data quality ([[data_integrity]]), and analyze.

::: node check_sheet
name: Check Sheet
type: Tool
summary: A simple structured form for collecting data in real time at the place where it is generated: tally sheets for frequencies, defect-location (concentration) diagrams, checklists and stratified data sheets. It is one of the seven basic quality tools.
aliases: Tally sheet, check sheet, defect concentration diagram, checklist
part_of: topic_data_collection
phase: Measure
is_a: seven_basic_quality_tools
feeds: pareto_chart, histogram
related: data_collection_plan, stratification
:::
### Types
- **Tally (frequency) check sheet:** marks per category per time period.
- **Defect location / concentration diagram:** a drawing of the product on which defects are marked where they occur, revealing spatial patterns (for example scratches always near a fixture clamp).
- **Measurement (distribution) check sheet:** tallies in measurement bins, which build a histogram as you collect.
- **Checklist:** confirms that required steps were done.

### Example: tally of invoice errors
| Error type | Mon | Tue | Wed | Thu | Fri | Total |
|---|---|---|---|---|---|---|
| Wrong price | ||||| | |||| | ||||| || | |||| | ||||| | 25 |
| Missing PO | ||| | || | |||| | ||| | || | 14 |
| Wrong quantity | || | | | ||| | || | | | 9 |
| Tax code | | | | | || | | | 4 |

Include stratification columns (who, where, when) so the data can be sliced later.

::: node sampling_methods
name: Sampling Methods
type: Concept
summary: How to select a subset of a population or process output so that it represents the whole: simple random, stratified, systematic, cluster and rational-subgroup sampling, plus the convenience and judgment samples to avoid when making inferences.
aliases: Sampling, random sampling, stratified sampling, systematic sampling, cluster sampling
part_of: topic_data_collection
phase: Measure
related: sampling_bias, rational_subgrouping, sample_size_determination, population_vs_sample
bok: ASQ CSSBB V.B.2 · IASSC 3.2
:::
| Method | How | When to use | Caution |
|---|---|---|---|
| **Simple random** | Every item has an equal chance (random numbers) | Homogeneous population with a sampling frame | Needs a list; may miss small subgroups |
| **Stratified** | Divide into strata (shift, product, region), then sample randomly within each | Strata differ; you want precision and representation | Strata must be defined in advance |
| **Systematic** | Every k-th item after a random start | Continuous production, records in sequence | Biased if a cycle coincides with k |
| **Cluster** | Randomly choose whole groups (boxes, branches), measure all inside | Population naturally grouped; travel costly | Less precise if clusters are internally similar |
| **Rational subgroup** | Small groups of consecutive items over time | SPC, short- vs long-term variation | See [[rational_subgrouping]] |
| **Convenience / judgment** | Whatever is easy or chosen by an "expert" | Exploration only | Not representative; avoid for inference ([[sampling_bias]]) |

**Process vs population sampling:** for an ongoing process (an enumerative vs analytic study, in Deming's terms), sample **over time**, covering all shifts, products and conditions, so that the sample represents how the process behaves, not just one snapshot.

::: node sampling_bias
name: Sampling Bias
type: Concept
summary: Systematic error introduced when the sample does not represent the population, for example through selection, survivorship, non-response, convenience, timing or self-selection. It cannot be fixed by increasing the sample size.
aliases: Selection bias, survivorship bias, non-response bias, sample bias
part_of: topic_data_collection
related: sampling_methods, case_literary_digest_1936, case_wald_survivorship
:::
| Bias | Description | Example |
|---|---|---|
| **Selection / coverage** | Sampling frame excludes part of the population | The 1936 *Literary Digest* poll used lists that over-represented wealthier voters ([[case_literary_digest_1936]]) |
| **Survivorship** | Only the "survivors" are observed | Analyzing returning aircraft only ([[case_wald_survivorship]]); studying only successful projects |
| **Non-response** | Those who respond differ from those who don't | Only very angry or very happy customers answer surveys |
| **Convenience** | Sampling what is easy | Measuring only the first parts of the day shift |
| **Timing / periodicity** | The sample coincides with a cycle | Every 10th part when a 10-cavity mold makes cavity 3 always sampled |
| **Self-selection / voluntary** | Participants choose themselves | Online reviews |

**Key lesson:** a huge biased sample is worse than a small random one. The *Literary Digest* received about 2.4 million responses and still predicted the wrong winner by a wide margin.

::: node data_integrity
name: Data Integrity & Accuracy
type: Concept
summary: Ensuring data are accurate, complete, consistent, timely and traceable from collection to analysis, through good collection design, validation checks, cleaning and an audit trail (the ALCOA principles: attributable, legible, contemporaneous, original, accurate).
aliases: Data quality, data cleaning, ALCOA
part_of: topic_data_collection
phase: Measure
related: data_collection_plan, measurement_system_analysis, outliers
bok: ASQ CSSBB V.B.3
:::
### Common data problems and checks
| Problem | Check / prevention |
|---|---|
| Transcription errors | Electronic capture, double entry, range checks |
| Missing values | Required fields; investigate the pattern of missingness (random or not?) |
| Duplicates | Unique IDs, de-duplication |
| Impossible values (negative time, 30 Feb) | Validation rules |
| Rounding / flinching (values avoid the spec limit) | Look for "notches" in histograms near limits |
| Unit inconsistencies (mm vs inch) | A single unit in the operational definition |
| Out-of-sequence time stamps | Synchronize clocks; audit trail |

**ALCOA** (used in regulated industries): data must be **A**ttributable (who/when), **L**egible, **C**ontemporaneous (recorded at the time), **O**riginal (or a certified copy), **A**ccurate. ALCOA+ adds complete, consistent, enduring and available.

**Never delete "outliers" without a documented assignable cause.** Investigate them ([[outliers]]).

::: node data_coding
name: Data Coding
type: Tool
summary: Transforming raw data into a more convenient form, for example by subtracting a constant, multiplying by a factor, or mapping categories and factor levels to codes (such as −1/+1 in DOE), while understanding how coding affects statistics.
aliases: Coding data, coded units, coded values
part_of: topic_data_collection
related: doe_terminology, data_transformation
phase: Measure
:::
### Effects of linear coding (x' = (x − a) ÷ b)
- Mean: x̄' = (x̄ − a) ÷ b, so decode with x̄ = b·x̄' + a.
- Standard deviation: s' = s ÷ |b|. The **additive** constant does not change the spread, so decode with s = |b|·s'.
- Capability ratios (Cp, Cpk) are unchanged if the specification limits are coded the same way.

**Example:** shaft diameters of 25.0123, 25.0087 … mm are recorded as microns from nominal: x' = (x − 25.000) × 1,000, giving 12.3, 8.7, … This is easier to record and less error-prone. A coded mean of 10.2 µm decodes to 25.0102 mm.

**DOE coding:** factor levels low/high → −1/+1, with the centre at 0. This makes effects comparable and the design orthogonal ([[doe_terminology]]).
