<!-- domain: lean_enterprise -->
# Lean Enterprise & Lean Tools

<!-- ======================================================== PRINCIPLES -->
::: node lean_five_principles
name: The Five Lean Principles
type: Principle
summary: Womack and Jones's five principles of Lean thinking (1996): specify value from the customer's perspective, identify the value stream and remove waste, make value flow, let the customer pull, and pursue perfection.
aliases: Lean principles, Lean Thinking principles, value-value stream-flow-pull-perfection
part_of: topic_lean_principles
developed_by: person_womack_jones
related: lean, value_stream_map, continuous_flow, push_vs_pull, kaizen
bok: ASQ CSSBB I.A.1 · IASSC 1.4
:::
| Principle | Meaning | Typical tools |
|---|---|---|
| **1. Value** | Define value precisely from the end customer's view: a specific product or service, at a specific price, at a specific time | VOC, Kano, CTQ |
| **2. Value stream** | Map all the actions needed to deliver it; eliminate those that create no value | VSM, VA/NVA analysis |
| **3. Flow** | Make the remaining value-creating steps flow without interruption, batches or waiting | Cells, one-piece flow, SMED, standard work |
| **4. Pull** | Produce only what the downstream customer requests, when requested | Kanban, supermarkets, FIFO, heijunka |
| **5. Perfection** | Pursue continuous improvement toward zero waste | Kaizen, PDCA, A3, hoshin kanri |

**Common mistake:** jumping straight to principle 3 or 4 (installing kanban) without principles 1 and 2. You may then make waste flow faster.

::: node value_added_vs_nva
name: Value-Added vs Non-Value-Added Activities
type: Concept
summary: Value-added (VA) activities change the form, fit or function of the product or service in a way the customer is willing to pay for, and are done right the first time. Non-value-added (NVA) activities are pure waste. Business-value-added (necessary NVA) activities are required by regulation or the current system but add no customer value.
aliases: VA NVA BVA, value-added analysis, necessary non-value-added, value add
part_of: topic_lean_principles
related: eight_wastes, waste_analysis, process_cycle_efficiency, value_stream_map
bok: ASQ CSSBB VI.D.3
:::
### The VA test (all three must be true)
1. The **customer cares** and would pay for it.
2. It **transforms** the product or service (physically or informationally).
3. It is **done right the first time** (rework is never VA).

| Category | Examples (insurance claim) | Strategy |
|---|---|---|
| **VA** | Assessing the claim, deciding coverage, paying the customer | Optimize |
| **BVA / necessary NVA** | Fraud check (regulatory), audit log | Minimize, automate, do in parallel |
| **NVA (waste)** | Waiting in queues, re-keying data, chasing missing documents, approvals by several people, transporting files | Eliminate |

**Reality check:** in many unimproved transactional processes, VA time is a small fraction of total lead time, often a few percent ([[process_cycle_efficiency]]).

::: node muda_mura_muri
name: Muda, Mura, Muri (the 3 Ms)
type: Concept
summary: The three Toyota categories of inefficiency: muda (waste, activities that add no value), mura (unevenness or variability in workload and flow) and muri (overburden of people or equipment beyond natural capacity). Mura and muri cause muda.
aliases: 3M, muda mura muri, waste unevenness overburden
part_of: topic_lean_principles
related: eight_wastes, heijunka, standard_work, variation
:::
| Term | Meaning | Example | Countermeasure |
|---|---|---|---|
| **Muda** | Waste | Waiting, rework, excess inventory | Waste elimination (TIMWOODS) |
| **Mura** | Unevenness | Month-end rush in invoicing; batchy orders | Leveling ([[heijunka]]), smaller batches |
| **Muri** | Overburden | 120% utilization, heavy lifting, unclear work | Standard work, ergonomics, capacity planning |

**The chain:** uneven demand (mura) leads to periods of overburden (muri) and periods of idleness. Overburden causes errors, breakdowns and injuries, which create muda. Toyota typically attacks **mura first** (leveling), because it drives the other two.

::: node toyota_production_system
name: Toyota Production System (TPS)
type: Methodology
summary: Toyota's integrated socio-technical system for producing the highest quality at the lowest cost with the shortest lead time by eliminating waste. It rests on the two pillars of just-in-time and jidoka, on a foundation of stability, standardized work, leveling and kaizen. It is the origin of Lean.
aliases: TPS, Toyota system, thinking production system
part_of: topic_lean_principles
developed_by: person_ohno, person_eiji_toyoda, person_kiichiro_toyoda, person_shingo, org_toyota
uses: just_in_time, jidoka, standard_work, heijunka, kaizen, kanban
related: tps_house, lean, toyota_way
:::
### Origins
After the Second World War, Toyota faced small, varied demand, little capital and a war-damaged economy, so it could not copy Ford's mass production. Eiji Toyoda and Taiichi Ohno developed TPS step by step from the 1950s to the 1970s, combining Sakichi Toyoda's **jidoka** (from the self-stopping loom) and Kiichiro Toyoda's **just-in-time** idea with Ohno's shop-floor experimentation (kanban, inspired by American supermarkets). Toyota's resilience after the 1973 oil crisis drew wide attention to the system.

### Core elements
- **Just-in-time:** [[takt_time|takt]], [[continuous_flow|flow]], [[push_vs_pull|pull]] ([[kanban]]).
- **Jidoka:** stop and fix on abnormality ([[andon]], [[poka_yoke]]); separate human from machine work.
- **Foundation:** [[heijunka]], [[standard_work]], [[kaizen]], stable and capable processes ([[tpm]], [[five_s]]).
- **People:** problem solving by everyone, [[respect_for_people]], [[genchi_genbutsu|go and see]].

**Key insight:** TPS is a **learning system**. Low inventory exposes problems, and people solve them with PDCA. Copying the tools without the problem-solving culture rarely yields Toyota's results ([[case_nummi]]).

::: node tps_house
name: The TPS House
type: Concept
summary: The house diagram of the Toyota Production System. The roof is the goal (best quality, lowest cost, shortest lead time); the two pillars are just-in-time and jidoka; the centre is people and continuous improvement; the foundation is stability, standardized work, heijunka and the Toyota philosophy.
aliases: House of Lean, TPS house, house of Toyota
part_of: topic_lean_principles
illustrates: toyota_production_system
related: just_in_time, jidoka, standard_work, heijunka
:::
```text
              ┌──────────────────────────────────────────────┐
   ROOF       │ Best quality · Lowest cost · Shortest lead     │
              │ time · Best safety · High morale               │
              ├──────────────┬────────────────┬──────────────┤
   PILLARS    │ JUST-IN-TIME │  People &      │   JIDOKA     │
              │ takt time    │  teamwork,     │ stop & notify│
              │ continuous   │  waste         │ abnormalities│
              │ flow, pull   │  reduction,    │ separate man │
              │ quick setup  │  kaizen        │ & machine    │
              ├──────────────┴────────────────┴──────────────┤
   FOUNDATION │ Heijunka · Standardized work · Kaizen          │
              │ Stability (5S, TPM, capable processes)         │
              │ Toyota Way philosophy                          │
              └──────────────────────────────────────────────┘
```
The house metaphor (often credited to Toyota executive Fujio Cho) stresses that every part is needed. A roof on one pillar collapses, and pillars without a stable foundation sink.

::: node toyota_way
name: The Toyota Way
type: Principle
summary: Toyota's management philosophy, documented internally in 2001 around two pillars (continuous improvement and respect for people) and described by Jeffrey Liker (2004) as 14 principles in four categories: Philosophy, Process, People and Partners, and Problem Solving.
aliases: Toyota Way 2001, Liker 14 principles, 4P model
part_of: topic_lean_principles
developed_by: org_toyota, person_liker
related: respect_for_people, toyota_production_system, genchi_genbutsu
:::
### Toyota Way 2001
- **Continuous improvement:** challenge, kaizen, genchi genbutsu.
- **Respect for people:** respect, teamwork.

### Liker's 14 principles (4P)
| Category | Principles |
|---|---|
| **Philosophy** | 1. Base decisions on a long-term philosophy, even at the expense of short-term goals |
| **Process** | 2. Create continuous flow to surface problems · 3. Use pull to avoid overproduction · 4. Level the workload (heijunka) · 5. Stop to fix problems, get quality right the first time · 6. Standardized tasks are the foundation of improvement · 7. Use visual control · 8. Use only reliable, thoroughly tested technology |
| **People & partners** | 9. Grow leaders who understand the work and teach it · 10. Develop exceptional people and teams · 11. Respect your extended network of partners and suppliers |
| **Problem solving** | 12. Go and see for yourself · 13. Decide slowly by consensus (nemawashi), implement rapidly · 14. Become a learning organization through reflection (hansei) and continuous improvement |

::: node respect_for_people
name: Respect for People
type: Principle
summary: One of the two pillars of the Toyota Way. It means challenging and developing people, involving them in improving their own work, ensuring safety and stability, listening, and never using improvement to eliminate the jobs of those who contributed it, not merely being polite.
aliases: Respect for humanity, people pillar
part_of: topic_lean_principles
related: toyota_way, kaizen, motivation_techniques, deming_14_points
:::
**In practice:** leaders go to the gemba to understand problems rather than blame; workers can stop the line ([[andon]]) and are thanked for it; standard work is written *with* operators; suggestions get fast responses; employment stability is protected so people are not punished for improving productivity (freed capacity is redeployed to growth or kaizen); people are developed through problem solving (A3 coaching).

**Why it matters for LSS:** deployments perceived as "doing more with fewer people" lose the frontline knowledge that finds and sustains improvements.

::: node lean_service
name: Lean in Services & Office (Lean Office)
type: Concept
summary: Applying Lean principles to transactional and knowledge work (finance, HR, IT, insurance, banking, government) by making invisible work and queues visible, standardizing repeatable tasks, removing handoffs and approvals, and managing work in process.
aliases: Lean office, transactional Lean, Lean administration, Lean government
part_of: topic_lean_principles
related: lean, value_stream_map, visual_management, kanban
:::
### Differences from manufacturing
- **Inventory is invisible:** emails, files in queues, tickets. Make it visible with boards and dashboards.
- **High variation** in work types and arrival times. Triage, segmentation, standard work for the repeatable parts.
- **The customer participates** in the process (forms, information), so mistake-proof the customer's inputs.
- **Knowledge work:** tasks vary, but the *process* (handoffs, approvals, rework) is just as wasteful.

### Typical wastes and fixes
| Waste | Office example | Fix |
|---|---|---|
| Waiting | Approvals sitting in inboxes | Approval thresholds, parallel approvals, SLAs |
| Overprocessing | Reports nobody reads, triple checks | Stop them, sample checks |
| Defects | Incomplete applications returned | Mistake-proofed e-forms, checklists at intake |
| Motion | Searching for files and information | 5S for shared drives, templates |
| Overproduction | Printing and preparing in advance "just in case" | Produce on demand |
| Skills | Experts doing data entry | Role redesign, automation |

::: node lean_healthcare
name: Lean Healthcare
type: Concept
summary: Applying Lean and Six Sigma to healthcare to improve patient safety, flow and experience: reducing waiting and delays, standardizing care processes, mistake-proofing, visual management and empowering staff to stop processes when patient safety is at risk.
aliases: Lean in healthcare, hospital Lean, Lean hospitals
part_of: topic_lean_principles
related: case_virginia_mason, case_who_surgical_checklist, case_keystone_icu, project_ed_wait_time
:::
### Common applications
Emergency department flow (door-to-doctor, length of stay), operating theatre turnover (a form of [[smed|SMED]]), lab turnaround time, medication safety ([[poka_yoke|mistake-proofing]], barcode scanning), standardized checklists ([[case_who_surgical_checklist|WHO]], [[case_keystone_icu|central lines]]), patient discharge planning, supply and [[kanban]] systems for wards, [[five_s|5S]] in clinical areas.

### Healthcare-specific considerations
Patients are not products (variation in patients is legitimate). Clinician autonomy and professional cultures must be respected. Safety and regulation come first. Data are often fragmented. Success stories, such as [[case_virginia_mason|Virginia Mason]]'s adaptation of TPS, emphasize leadership commitment and a patient-safety focus.

<!-- ============================================================= WASTES -->
::: node eight_wastes
name: The Eight Wastes (TIMWOODS / DOWNTIME)
type: Concept
summary: The eight forms of muda: Transportation, Inventory, Motion, Waiting, Overproduction, Overprocessing, Defects and Skills (unused talent). Taiichi Ohno defined the first seven; the eighth was added later in the West.
aliases: 8 wastes, seven wastes, TIMWOODS, DOWNTIME, muda types, 7 wastes
part_of: topic_wastes
developed_by: person_ohno
related: muda_mura_muri, value_added_vs_nva, waste_analysis
bok: ASQ CSSBB VII.B.1 · IASSC 1.4
:::
| Waste | Manufacturing example | Office / service example | Healthcare example |
|---|---|---|---|
| [[waste_transportation|**T**ransportation]] | Moving parts between distant departments | Routing documents to many desks | Moving patients between floors |
| [[waste_inventory|**I**nventory]] | Raw material, WIP, finished goods piles | Email backlog, unprocessed claims | Expired supplies, overstocked drugs |
| [[waste_motion|**M**otion]] | Bending and walking to fetch tools | Searching shared drives | Nurses walking to supply rooms |
| [[waste_waiting|**W**aiting]] | Operator watching a machine cycle | Waiting for approvals | Patients in waiting rooms |
| [[waste_overproduction|**O**verproduction]] | Building ahead of demand | Reports nobody reads | Unnecessary tests |
| [[waste_overprocessing|**O**verprocessing]] | Polishing hidden surfaces | Redundant data entry and signatures | Repeated patient history taking |
| [[waste_defects|**D**efects]] | Scrap, rework | Data errors, missing information | Medication errors, readmissions |
| [[waste_skills|**S**kills]] | Operators' ideas ignored | Experts doing clerical tasks | Nurses doing transport tasks |

**DOWNTIME** ordering: Defects, Overproduction, Waiting, Non-utilized talent, Transportation, Inventory, Motion, Extra-processing.

**Ohno's view:** overproduction is the **worst waste**, because it creates and hides all the others (inventory, transport, motion, defects found late).

::: node waste_transportation
name: Waste of Transportation
type: Waste
summary: Unnecessary movement of materials, products, documents or information between locations. It adds cost, time and damage risk but no value.
aliases: Transport waste, conveyance
part_of: topic_wastes
is_a: eight_wastes
related: spaghetti_diagram, cellular_manufacturing, milk_run
:::
**Causes:** functional (process village) layouts, distant warehouses, large batches, poor information systems (physical paper routing), multiple handling steps.

**Countermeasures:** flow layouts and [[cellular_manufacturing|cells]], point-of-use storage, co-locating sequential steps, electronic workflows, [[milk_run|milk runs]] for necessary movement.

**Metric:** distance travelled per unit ([[spaghetti_diagram]]), number of handlings, damage rate.

::: node waste_inventory
name: Waste of Inventory
type: Waste
summary: Any material, work in process, finished goods or information (queues, backlogs) beyond what is needed to meet immediate demand. It ties up cash and space, hides problems and lengthens lead time.
aliases: Inventory waste, excess inventory, WIP waste
part_of: topic_wastes
is_a: eight_wastes
related: wip, littles_law, kanban, batch_size_reduction
:::
**Why it hurts:** carrying cost (often estimated at 15–30% of the inventory value per year, from capital, storage, obsolescence and handling), longer lead time ([[littles_law]]), defects hidden in large batches, and the "water level" that hides problems such as unreliable machines and long setups.

**Causes:** overproduction, big batches (long setups), unreliable processes ("just in case" buffers), forecasting errors, unbalanced flow.

**Countermeasures:** pull ([[kanban]]), [[smed]] → smaller batches, [[heijunka]], better reliability ([[tpm]]), WIP limits ([[conwip]]).

::: node waste_motion
name: Waste of Motion
type: Waste
summary: Unnecessary movement of people within a workstation or area (reaching, bending, walking, searching, turning) that adds no value and can cause fatigue and injury.
aliases: Motion waste, unnecessary movement
part_of: topic_wastes
is_a: eight_wastes
related: five_s, spaghetti_diagram, standard_work, person_gilbreths
:::
**Examples:** walking to a distant printer, searching for tools, bending to pick from the floor, double-handling parts, clicking through 12 screens to find data.

**Countermeasures:** [[five_s|5S]] (everything at the point of use), ergonomic workstation design (the "strike zone" between waist and shoulders), [[standard_work]], [[spaghetti_diagram]] analysis, software UX improvements.

Motion study goes back to the [[person_gilbreths|Gilbreths]] and their therbligs.

::: node waste_waiting
name: Waste of Waiting
type: Waste
summary: Idle time when people, equipment, information or products wait for the next step, such as waiting for material, approvals, machines, information or customers. For products and patients it is usually the largest part of lead time.
aliases: Waiting waste, idle time, delay, queue time
part_of: topic_wastes
is_a: eight_wastes
related: wiq, line_balancing, smed, lead_time
:::
**Two perspectives:**
- **People waiting:** an operator watching a machine, staff waiting for the system, a doctor waiting for a lab result. Countermeasures: balance work ([[line_balancing]]), separate human and machine work ([[jidoka]]), multi-machine handling.
- **Work waiting:** products, documents or patients in queues. Countermeasures: reduce batches, level arrivals ([[heijunka]]), cut setups ([[smed]]), elevate the bottleneck ([[theory_of_constraints]]), cap WIP.

::: node waste_overproduction
name: Waste of Overproduction
type: Waste
summary: Producing more, sooner or faster than the next process or customer needs. Taiichi Ohno called it the worst waste, because it generates inventory, transport, motion and hidden defects, and consumes capacity needed for what customers actually want.
aliases: Overproduction, producing ahead
part_of: topic_wastes
is_a: eight_wastes
related: push_vs_pull, kanban, just_in_time, takt_time
:::
**Causes:** push scheduling to forecasts, large batches, incentives on local output or utilization, long setups, unreliable processes ("build extra in case of scrap"), keeping people "busy".

**Countermeasures:** produce to [[takt_time|takt]], pull systems ([[kanban]], [[supermarket|supermarkets]]), small batches and quick changeovers ([[smed]]), measuring output against demand rather than utilization.

**Office version:** printing reports in advance, preparing documents nobody requested, copying everyone on emails.

::: node waste_overprocessing
name: Waste of Overprocessing (Extra Processing)
type: Waste
summary: Doing more work than the customer requires or values: unnecessary steps, tighter tolerances than needed, redundant inspections, approvals and data entry, or using more complex equipment than necessary.
aliases: Overprocessing, extra processing, inappropriate processing
part_of: topic_wastes
is_a: eight_wastes
related: value_added_vs_nva, tolerance_design, kano_model
:::
**Examples:** polishing surfaces the customer never sees; three signatures for a low-value purchase; re-entering the same data in several systems; over-tight tolerances (designers adding "safety" to specifications); a 40-page report when a one-page A3 would do.

**Countermeasures:** clarify the real customer requirements (VOC, [[kano_model]]), challenge every step ("what if we stopped doing this?"), set tolerances by function ([[tolerance_design]]), integrate systems, and use risk-based approval thresholds.

::: node waste_defects
name: Waste of Defects
type: Waste
summary: Work that contains errors and requires inspection, rework, scrap, replacement or correction, plus the downstream consequences (complaints, warranty, lost customers). It is where Lean meets Six Sigma.
aliases: Defects waste, rework, scrap, errors
part_of: topic_wastes
is_a: eight_wastes
related: copq, hidden_factory, poka_yoke, jidoka, six_sigma
:::
**Costs:** see [[copq|COPQ]] and the [[hidden_factory]].

**Countermeasures:**
- Lean: [[jidoka]], [[poka_yoke]], [[source_inspection]], [[standard_work]], stop-the-line culture.
- Six Sigma: root cause analysis, variation reduction, capability improvement, SPC.

**Key point:** defects found late, after a large batch, are far more expensive than defects found immediately. One-piece flow gives fast feedback.

::: node waste_skills
name: Waste of Unused Skills (Non-Utilized Talent)
type: Waste
summary: Failing to use people's knowledge, skills, creativity and improvement ideas, for example by not involving frontline workers, assigning experts to low-value tasks, or ignoring suggestions. It is the eighth waste added to Ohno's seven.
aliases: Non-utilized talent, unused creativity, skills waste, eighth waste
part_of: topic_wastes
is_a: eight_wastes
related: respect_for_people, kaizen, quality_circles
:::
**Symptoms:** few or no employee suggestions; decisions made far from the gemba; highly trained staff doing clerical work; people trained but never given a chance to use the skills.

**Countermeasures:** daily kaizen and suggestion systems with fast feedback, involvement in DMAIC teams, cross-training, delegating decisions to the lowest competent level, role redesign (top-of-licence practice in healthcare).

<!-- ============================================================ FLOW / PULL -->
::: node continuous_flow
name: Continuous (One-Piece) Flow
type: Tool
summary: Moving products or work items one at a time (or in very small, consistent batches) through a sequence of processes without stopping, with each step making just what the next step needs. It minimizes lead time, WIP and the delay in finding defects.
aliases: One-piece flow, single-piece flow, flow production, make one move one
part_of: topic_flow_pull
phase: Improve
uses: takt_time, cellular_manufacturing, line_balancing
reduces: waste_waiting, waste_inventory, waste_overproduction
related: batch_size_reduction, lean_five_principles
bok: ASQ CSSBB VII.B.2
:::
### Batch-and-queue vs one-piece flow
3 steps, each taking 1 minute per unit, for an order of 10 units:

| | Batch of 10 | One-piece flow |
|---|---|---|
| First unit finished | 21 min | **3 min** |
| Whole order finished | 30 min | **12 min** |
| WIP between steps | Up to 10 | 0–1 |
| Defect found at step 3 means... | up to 10 bad units already made | 1 unit |

### Prerequisites
Stable, capable processes (TPM, SPC), short changeovers ([[smed]]), work balanced to takt ([[line_balancing]]), co-located steps ([[cellular_manufacturing|cells]]), and multi-skilled people. Where continuous flow is impossible (shared resources, long setups, distant suppliers), use **pull** with [[supermarket|supermarkets]] or [[fifo_lane|FIFO lanes]].

::: node push_vs_pull
name: Push vs Pull Systems
type: Concept
summary: Push systems release work according to a schedule or forecast, regardless of downstream status, so inventory builds up. Pull systems authorize production only when downstream consumption signals a need (kanban, CONWIP), which caps WIP and links production to real demand.
aliases: Pull system, push system, pull production
part_of: topic_flow_pull
related: kanban, conwip, supermarket, littles_law, just_in_time
bok: ASQ CSSBB VII.B
:::
| | Push | Pull |
|---|---|---|
| Trigger | Schedule / forecast (MRP) | Consumption signal |
| WIP | Uncontrolled; grows when downstream is slow | Capped |
| Lead time | Long, variable | Short, predictable ([[littles_law]]) |
| Reaction to demand change | Slow (re-forecast) | Quick |
| Problems | Hidden by inventory | Exposed (no buffer) |
| Typical use | Long-lead purchases, one-off projects | Repetitive items, replenishment |

**Hybrid systems** are common: schedule only the [[pacemaker_process]] (push to one point) and pull everything upstream. MRP can plan the materials while kanban controls execution.

::: node kanban
name: Kanban
type: Tool
summary: A visual signal (card, bin, electronic message) that authorizes production or withdrawal of a specific quantity of a specific item when the downstream process consumes it. It is the main mechanism of pull systems and caps work in process.
aliases: Kanban card, kanban system, e-kanban, two-bin system
part_of: topic_flow_pull
phase: Improve, Control
developed_by: person_ohno, org_toyota
uses: supermarket
is_a: push_vs_pull
reduces: waste_overproduction, waste_inventory
related: just_in_time, conwip, littles_law
bok: ASQ CSSBB VII.B.2 · IASSC 5.1
requires: push_vs_pull, lead_time
:::
### Types
- **Withdrawal (conveyance) kanban:** authorizes moving parts from the supermarket to the user.
- **Production kanban:** authorizes the upstream process to make a quantity.
- **Signal kanban:** for batch processes such as presses (a triangle kanban triggers a batch at a reorder point).
- **Supplier kanban,** e-kanban, and the **two-bin system** (when one bin empties, it is the signal to refill while the second bin is used).

### Ohno's six rules of kanban
1. The downstream process withdraws exactly the items and quantities indicated by the kanban.
2. The upstream process produces exactly the items, quantities and sequence indicated.
3. Nothing is made or moved without a kanban.
4. A kanban is always attached to the goods.
5. Defective parts are never sent downstream (100% defect-free).
6. Reduce the number of kanbans gradually, to expose and solve problems.

### Sizing
```formula
Number of kanbans N = D × L × (1 + SS) / C
D = demand per time unit, L = replenishment lead time, SS = safety factor, C = container quantity
```

**Kanban in knowledge work:** visual boards with WIP limits per column, used for software and service teams.

{{example:kanban_sizing}}

::: node supermarket
name: Supermarket (Pull System Store)
type: Tool
summary: A controlled store of a fixed amount of standard inventory placed between two processes that cannot be linked by continuous flow. The downstream process withdraws what it needs, and the upstream process replenishes only what was taken.
aliases: Supermarket pull, kanban supermarket, store
part_of: topic_flow_pull
phase: Improve
uses: kanban
related: push_vs_pull, fifo_lane, pacemaker_process
:::
Ohno said he was inspired by American supermarkets, where shelves are restocked only as customers take goods.

**When to use it:** between processes with different cycle times or batch requirements (a press feeding several assembly lines), at shared resources, or for distant suppliers.

**Design:** a fixed location per part number, maximum and minimum quantities, a visual status, FIFO rotation, a kanban loop for replenishment.

**VSM icon:** a sideways "E" shape (open-ended shelves).

::: node conwip
name: CONWIP (Constant Work in Process)
type: Tool
summary: A pull system that caps the total WIP in a production line or process. A new job is released only when a finished job leaves, regardless of part number, which makes it simpler than kanban for high-mix environments while keeping lead time controlled.
aliases: CONWIP, constant WIP, WIP cap
part_of: topic_flow_pull
is_a: push_vs_pull
uses: littles_law
alternative_to: kanban
phase: Improve
:::
Introduced by Spearman, Woodruff and Hopp (1990).

**Logic:** with total WIP fixed at W and throughput TH, lead time = W ÷ TH ([[littles_law]]). Cards are attached to jobs, not to part numbers. Jobs enter in a planned sequence from a backlog.

**Advantages:** works for custom, high-mix work (job shops, offices, software); a single parameter to tune; no inventory of each part number.

**Example:** an engineering change office caps active changes at 30. Throughput is 10 per week, so the lead time is about 3 weeks. Before the cap, 90 changes were active and the lead time was about 9 weeks.

::: node fifo_lane
name: FIFO Lane
type: Tool
summary: A first-in-first-out queue with a maximum capacity between two decoupled processes. Work flows in sequence, and the upstream process stops when the lane is full. It is used where a supermarket is impractical (custom or expensive items).
aliases: FIFO, first in first out lane, sequential pull
part_of: topic_flow_pull
is_a: push_vs_pull
related: supermarket, pacemaker_process, conwip
phase: Improve
:::
**Rules:** a strict first-in-first-out order; a maximum quantity (marked on the floor or rack); when full, upstream stops and helps elsewhere or works on improvement; when empty, downstream signals the problem.

**Use:** between a pacemaker and downstream steps, or for custom products that cannot be stocked in a supermarket. **VSM icon:** "FIFO" on a lane with a max quantity.

::: node heijunka
name: Heijunka (Production Leveling)
type: Tool
summary: Leveling the volume and mix of production over time (for example, making a little of every product every day in a repeating sequence instead of large batches of each), so that upstream processes and suppliers see stable, predictable demand. It is often implemented with a heijunka box.
aliases: Production leveling, load leveling, heijunka box, level scheduling, mixed-model scheduling, EPEI
part_of: topic_flow_pull
phase: Improve
uses: pacemaker_process, takt_time
reduces: muda_mura_muri
related: kanban, smed, batch_size_reduction
:::
### Example
Weekly demand is 200 A, 120 B and 80 C (400 units, 5 days).
- **Batch schedule:** Mon–Tue A, Wed–Thu B, Fri C. Upstream sees wild swings, and finished-goods inventory is high.
- **Leveled daily:** 40 A, 24 B and 16 C every day, in a repeating sequence such as A-B-A-C-A-B-A-B-A-C… (mix leveling).

### Heijunka box
A wall cabinet with columns for time intervals (the "pitch", for example 20 minutes = takt × pack quantity) and rows for products. Kanban cards placed in the slots release the work at a steady pace.

**EPEI (every part every interval)** measures how often every part can be made. Shorter changeovers ([[smed]]) shorten EPEI and allow more leveling.

::: node pacemaker_process
name: Pacemaker Process
type: Concept
summary: The single process in a value stream that is scheduled by customer orders and sets the pace for the whole stream. Processes downstream of it flow in FIFO, and processes upstream are pulled by it (supermarkets and kanban).
aliases: Pacemaker, scheduling point
part_of: topic_flow_pull
related: heijunka, push_vs_pull, value_stream_map, fifo_lane
:::
**Choosing it:** usually the most downstream process that runs in continuous flow (often final assembly). Scheduling one point only, instead of every process, simplifies control and reduces mura. The **heijunka box** levels the work released to the pacemaker. In custom (make-to-order) streams the pacemaker may be further upstream, followed by FIFO lanes.

::: node batch_size_reduction
name: Batch Size Reduction
type: Concept
summary: Lowering the quantity processed or moved at once, which cuts lead time, WIP, defect exposure and response time. It is made economical by reducing setup and transaction costs (SMED, automation), which shifts the classic economic order quantity trade-off.
aliases: Small lots, lot size reduction, EOQ, economic order quantity
part_of: topic_flow_pull
phase: Improve
uses: smed
related: continuous_flow, heijunka, waste_inventory, littles_law
:::
```formula
EOQ = √( 2 D S / H )      D = annual demand, S = setup (ordering) cost, H = holding cost per unit per year
```
**Insight:** EOQ treats setup cost S as fixed. Lean attacks S. Cutting setup cost by 75% (S/4) halves the economic batch size (√(1/4) = 1/2), and with further SMED, batches can approach one.

**Example:** D = 12,000/yr, S = $200 per setup, H = $6/unit/yr gives EOQ = √(2 × 12,000 × 200 / 6) = **894 units**. After SMED, S = $25 gives EOQ = **316 units**, which roughly divides cycle stock by 2.8.

::: node cellular_manufacturing
name: Cellular Manufacturing (Work Cells)
type: Tool
summary: Arranging the equipment and people needed to make a product family close together, often in a U-shape, in process sequence, to enable one-piece flow, flexible staffing to takt, short travel and immediate feedback.
aliases: Work cell, U-shaped cell, manufacturing cell, cell layout
part_of: topic_flow_pull
phase: Improve
uses: continuous_flow, line_balancing, standard_work
reduces: waste_transportation, waste_motion, waste_inventory
related: cluster_analysis, chaku_chaku
:::
### Why a U-shape?
- The start and end are close, so one operator can handle both the first and last operations (pacing the cell's output to input).
- Operators can cover adjacent stations flexibly: add or remove people as demand (takt) changes.
- Communication and help-chains are easy, and walking is short.

### Steps
1. Choose the **product family** (a product-process matrix or [[cluster_analysis]]).
2. Compute [[takt_time]] and work content.
3. Arrange the equipment in sequence. Use right-sized, movable machines rather than "monuments".
4. Design [[standard_work]] and balance the operators ([[line_balancing]]).
5. Add point-of-use materials ([[water_spider]] replenishment), visual controls and [[andon]].

**Chaku-chaku** ("load-load") cells: machines unload automatically, so the operator just loads the next machine while walking the loop.

::: node chaku_chaku
name: Chaku-Chaku
type: Term
summary: Japanese for "load-load". A cell design in which machines automatically eject finished parts, so the operator only has to load each machine in turn while walking around the cell.
aliases: Chaku chaku, load-load
part_of: topic_flow_pull
related: cellular_manufacturing, jidoka
:::
Chaku-chaku combines [[jidoka|jidoka]] (machines run and stop unattended) with flow. It minimizes operator time per unit, because the operator does only VA loading and walking.

::: node line_balancing
name: Line Balancing
type: Tool
summary: Distributing work elements among stations or operators so that each workload is as equal as possible and no greater than takt time. It minimizes the number of operators, idle time and bottlenecks.
aliases: Operator balancing, workload balancing, balance efficiency
part_of: topic_flow_pull
phase: Improve
uses: takt_time, yamazumi_chart, time_study
related: cycle_time, standard_work, constraint_bottleneck
bok: ASQ CSSBB VII.B
requires: takt_time, cycle_time, time_study
:::
```formula
Minimum operators = ⌈ Total work content / Takt time ⌉
Balance efficiency = Total work content / (Number of operators × Takt time) × 100%
(alternatively ÷ (operators × max station time) for the realized line)
```
### Steps
1. Measure the work elements ([[time_study]]) and their precedence constraints.
2. Compute takt and the minimum number of operators.
3. Assign elements to operators so that each load is at most takt (fill each operator up to takt; leave the remainder for the last operator, who becomes a candidate for kaizen).
4. Visualize with a [[yamazumi_chart]], remove waste in the elements, and re-balance.

{{example:takt_line_balance}}

::: node yamazumi_chart
name: Yamazumi Chart
type: Chart
summary: A stacked bar chart ("yamazumi" = stack up) showing the work content of each operator or station broken into its elements, often colour-coded as value-added or non-value-added, against a takt time line. It is used to balance work and target waste.
aliases: Operator balance chart, OBC, stacked bar chart, yamazumi board
part_of: topic_flow_pull
is_a: line_balancing
related: takt_time, standard_work
phase: Measure, Improve
:::
**Reading it:** bars above the takt line are bottlenecks; bars far below show idle time; NVA segments are kaizen targets. Teams often build physical yamazumi boards with magnets or sticky notes per element, which makes it easy to "move work" between operators during a kaizen event. See the computed chart in [[line_balancing]].

::: node just_in_time
name: Just-in-Time (JIT)
type: Concept
summary: Producing and delivering the right item, in the right quantity, at the right time, only as needed by the next process or customer. It is one of the two pillars of TPS, built on takt time, continuous flow and pull, and it exposes problems by minimizing buffers.
aliases: JIT, just in time
part_of: topic_flow_pull
developed_by: person_kiichiro_toyoda, person_ohno
uses: takt_time, continuous_flow, kanban
related: toyota_production_system, push_vs_pull
:::
### Requirements
Stable, capable processes; quick changeovers; reliable equipment; leveled schedules; close supplier partnerships; disciplined pull.

### Risks and the lesson of disruptions
Lean supply chains are vulnerable when *rare, systemic* disruptions hit: the 2011 Tōhoku earthquake and tsunami, the 2011 Thai floods, and the 2020–2022 semiconductor shortage. The lesson most companies drew is not "abandon JIT" but **strategic buffering**: know the critical single-source parts and hold safety stock or dual sources for them. Toyota itself was widely reported to have built up stocks of critical semiconductors after 2011, which helped it in the early phase of the 2021 chip shortage.

::: node milk_run
name: Milk Run
type: Tool
summary: A scheduled, repeating delivery route that collects or delivers small quantities from or to multiple points (suppliers or line-side locations) at fixed times. It enables frequent, small-lot replenishment with high vehicle utilization.
aliases: Milk-run delivery, tugger route, mizusumashi route
part_of: topic_flow_pull
related: water_spider, kanban, waste_transportation
phase: Improve
:::
**External milk run:** one truck visits suppliers A, B and C in sequence every 2 hours, instead of each supplier sending a full truckload once a week. Inventory drops and arrival times become predictable.

**Internal milk run:** a tugger train follows a fixed route and timetable, delivering kanban-ordered parts to the line and collecting empty containers ([[water_spider]]).

::: node water_spider
name: Water Spider (Mizusumashi)
type: Role
summary: A material handler (Japanese mizusumashi, "water strider") who follows a standard route and timing to replenish line-side materials, collect kanbans and empties, and support operators, so production operators can stay focused on value-added work.
aliases: Mizusumashi, material handler, line feeder
part_of: topic_flow_pull
related: milk_run, kanban, standard_work
:::
**Standard work for the water spider:** a fixed route and cycle (for example a 20-minute loop), what to pick and deliver, kanban collection points, extra tasks within the loop. A well-run water spider role is skilled. It is often a step toward team leader, because it requires knowledge of the whole line.

<!-- ======================================================= WORKPLACE ORG -->
::: node five_s
name: 5S
type: Tool
summary: A workplace organization method with five steps: Sort (seiri), Set in order (seiton), Shine (seiso), Standardize (seiketsu) and Sustain (shitsuke). It creates a clean, orderly and visual workplace where abnormalities are obvious, and is a foundation for standard work, TPM and safety.
aliases: 5S, 6S, five S, seiri seiton seiso seiketsu shitsuke, red tag
part_of: topic_workplace_org
phase: Improve, Control
reduces: waste_motion, waste_waiting
related: visual_management, standard_work, tpm, autonomous_maintenance
bok: ASQ CSSBB VIII.B · IASSC 5.1
:::
| S | Japanese | Meaning | Practical actions |
|---|---|---|---|
| **Sort** | Seiri | Remove what is not needed | **Red-tag** campaign: tag unneeded items, move them to a holding area, decide (dispose, relocate, keep) |
| **Set in order** | Seiton | A place for everything, everything in its place | Point-of-use storage, shadow boards, labels, floor markings, frequency-based placement |
| **Shine** | Seiso | Clean and inspect | Cleaning schedules; "cleaning is inspection", which finds leaks, cracks and loose bolts |
| **Standardize** | Seiketsu | Make the first three routine | Standard checklists, visual standards, photos of the ideal state |
| **Sustain** | Shitsuke | Discipline and habit | Audits (scored 1–5), leader walks, recognition |

**6S** adds **Safety**. Some organizations also use **7S** (adding Security or Spirit).

### Audit example (score 0–5 per S, per area)
Sort 4 · Set 3 · Shine 4 · Standardize 2 · Sustain 2 = **15/25**. Standardize and Sustain are typically the weakest, as here.

**Pitfall:** treating 5S as a one-time clean-up ("5S day"). Without Standardize and Sustain (leader routines, audits), it typically decays within weeks. 5S is about making abnormalities visible, not about cleanliness for its own sake.

::: node visual_management
name: Visual Management (Visual Factory)
type: Tool
summary: Designing the workplace so that standards, status, performance and abnormalities can be understood at a glance by anyone, using visual displays (information) and visual controls (which guide behaviour or prevent and stop deviations).
aliases: Visual factory, visual controls, visual workplace, hour-by-hour board, production board
part_of: topic_workplace_org
phase: Control
uses: five_s, andon
related: performance_dashboard, kanban, leader_standard_work
bok: ASQ CSSBB VIII.B.2 · IASSC 5.1
:::
### Levels of visual tools (weakest → strongest)
1. **Visual indicators:** show information (signs, labels, displays).
2. **Visual signals:** grab attention (andon lights, alarms).
3. **Visual controls:** limit behaviour (floor markings, max/min lines, shadow boards, kanban slots).
4. **Visual guarantees:** physically prevent errors ([[poka_yoke]]).

### Examples
Hour-by-hour production boards (planned vs actual, with reasons for misses), kanban squares, colour-coded gauges (green, yellow and red zones), andon towers, team KPI boards with control charts, standard work posted at the station, status boards in offices and hospitals (bed boards).

**The test:** can a stranger walk in and tell within 5 minutes whether the area is on track, and what the problems are?

::: node standard_work
name: Standard Work (Standardized Work)
type: Tool
summary: The currently best known, safest and most efficient way to perform a task, documented with its three elements (takt time, work sequence and standard work-in-process) and developed by the people who do the work. It is the baseline for stability, training and kaizen.
aliases: Standardized work, standard operating procedure, SOP, standard work instruction
part_of: topic_workplace_org
phase: Improve, Control
uses: takt_time, time_study, standard_work_combination_sheet
related: work_instructions, kaizen, twi, leader_standard_work, process_documentation
bok: ASQ CSSBB VIII.B · IASSC 5.1
:::
### The three elements
1. **Takt time:** the required pace.
2. **Work sequence:** the order of work elements an operator performs within takt.
3. **Standard WIP:** the minimum inventory within the process needed to keep the operation flowing (for example 1 part in each machine).

### Documents
Production capacity sheet (machine capacity), **[[standard_work_combination_sheet|standard work combination table]]** (manual, machine and walking time vs takt), **standard work chart** (layout with the walk path and standard WIP), and job instruction sheets ([[twi|TWI]]).

### Principles
- *"Without standards, there can be no kaizen."* (attributed to Taiichi Ohno) Improvement means improving the standard.
- Operators and team leaders write and update the standard. It is not imposed by engineers.
- A standard must be **followed and audited** ([[leader_standard_work]]). Deviations are problems to solve, not people to blame.

::: node standard_work_combination_sheet
name: Standard Work Combination Sheet
type: Tool
summary: A standard work document that charts, for each work element of an operator's cycle, the manual time, automatic machine time and walking time on a timeline against takt time, revealing waiting, overlap opportunities and whether the cycle fits takt.
aliases: Standard work combination table, SWCT, work combination chart
part_of: topic_workplace_org
is_a: standard_work
related: takt_time, time_study, line_balancing
phase: Improve
:::
**Example (operator running 2 machines, takt = 60 s)**
| # | Element | Manual (s) | Auto (s) | Walk (s) |
|---|---|---|---|---|
| 1 | Unload/load lathe & start | 12 | 40 | – |
| 2 | Walk to mill | – | – | 4 |
| 3 | Unload/load mill & start | 10 | 35 | – |
| 4 | Deburr & inspect part | 15 | – | – |
| 5 | Walk back to lathe | – | – | 4 |
| **Total operator work** | | **37** | | **8** → **45 s of work** |

**Reading the timeline:** the lathe is started at second 12 and runs automatically for 40 s, so it finishes at second 52. The operator is back at the lathe at second 45 (12 + 4 + 10 + 15 + 4) and **waits 7 s**, so the real cycle is **52 s**. That fits the 60 s takt. Meanwhile the mill (started at second 26, 35 s automatic) finishes at second 61, before the operator returns to it at about second 68, so the operator never waits for the mill. The combination sheet makes this hidden waiting visible. Options: shorten the lathe's automatic cycle, or move a useful manual task (such as part of the deburring) into the 7-second window. Either brings the cycle down to 45 s and frees capacity.

::: node leader_standard_work
name: Leader Standard Work
type: Tool
summary: Structured, documented routines for team leaders, supervisors and managers (gemba walks, tiered huddles, checking visual controls and adherence to standards, following up on problems) that sustain Lean systems and make leadership predictable.
aliases: LSW, leader routines, tiered huddles, daily management system
part_of: topic_workplace_org
phase: Control
uses: gemba_walk, visual_management
related: standard_work, sustaining_improvements, layered_process_audits
:::
### Typical elements
- **Tiered daily huddles** (for example: team at 08:00 → area at 08:30 → plant at 09:00), reviewing safety, quality, delivery and cost, with problems escalated upward and help flowing downward.
- **Gemba walks** with standard checkpoints: are the standards followed? Are the boards up to date? What are the problems?
- **Audits of standard work and 5S** ([[layered_process_audits]]).
- **Problem-solving follow-up** (A3 coaching).

David Mann's *Creating a Lean Culture* (2005) argues that leader standard work takes up a large share of the time of front-line leaders, and a smaller but still significant share at higher levels. It is the "missing link" that sustains Lean gains.

<!-- =================================================== QUALITY AT SOURCE -->
::: node jidoka
name: Jidoka (Autonomation)
type: Principle
summary: "Automation with a human touch": equipment and people detect abnormalities and stop immediately, so defects are not passed on and the problem is fixed at its source. It is the second pillar of TPS, originating in Sakichi Toyoda's self-stopping loom.
aliases: Autonomation, automation with a human touch, stop on abnormality, built-in quality
part_of: topic_quality_at_source
developed_by: person_sakichi_toyoda, org_toyota
uses: andon, poka_yoke
related: toyota_production_system, event_1924_toyoda_loom, source_inspection
:::
### The jidoka cycle
1. **Detect** the abnormality (sensor, poka-yoke, an operator's judgment).
2. **Stop** the machine or line.
3. **Fix** or correct the immediate condition (contain).
4. **Investigate** the root cause and install a countermeasure so it cannot recur.

### Benefits
- **Quality:** defects are not mass-produced or passed downstream.
- **Productivity:** separating human work from machine work lets one person attend several machines, since machines stop themselves.
- **Learning:** every stop is a visible problem to solve.

**Service jidoka:** a claims system that refuses to proceed with missing mandatory data; a surgical "time-out" that stops the procedure until the checks are complete.

::: node poka_yoke
name: Poka-Yoke (Mistake-Proofing)
type: Tool
summary: Devices or methods that prevent errors from occurring, or make them immediately obvious so they cannot become defects. They are classified as contact, fixed-value (counting) and motion-step (sequence) methods, with control (prevent or stop) or warning functions. The concept was developed by Shigeo Shingo.
aliases: Mistake-proofing, error-proofing, poka yoke, baka-yoke, fail-safe
part_of: topic_quality_at_source
phase: Improve, Control
developed_by: person_shingo
reduces: waste_defects
related: jidoka, source_inspection, zero_quality_control, detection_rating, control_plan
bok: ASQ CSSBB VIII.B · IASSC 5.1
:::
### Methods
| Method | Principle | Examples |
|---|---|---|
| **Contact** | Physical shape, size, position or colour reveals or prevents errors | Asymmetric connectors that fit only one way; locating pins; part-present sensors |
| **Fixed-value (counting)** | A known number of items or actions must be completed | Kit trays with one pocket per part; a torque tool that counts bolts |
| **Motion-step (sequence)** | Steps must be done in the correct order | The next step is enabled only after the previous one is confirmed; checklists in software flows |

### Functions
- **Control (prevention) type:** stops the process or physically prevents the error (strongest).
- **Warning type:** alerts with lights or buzzers (weaker, because people can ignore it).

### Real-world examples
- **Fuel nozzles:** in many countries, unleaded petrol nozzles are smaller than diesel or leaded ones, so they fit only the matching filler necks.
- **Medical gas connectors:** pin-index and diameter-index safety systems prevent connecting the wrong gas to a patient.
- **ATMs that return the card before dispensing cash,** so the card is not forgotten.
- **Cars that will not start unless in Park** (or with the clutch pressed); microwave ovens that stop when the door opens.
- **Spell-checkers and form validation** in software (warning type).

### Shingo's insight
Errors (human mistakes) are inevitable. Defects are not. Separate the two: detect the error and correct it before it becomes a defect ([[zero_quality_control]]).

::: node andon
name: Andon
type: Tool
summary: A visual (and often audible) signal system, such as a cord, button or light, that lets operators call for help and, if necessary, stop the process when they detect an abnormality, so that problems are surfaced and solved immediately.
aliases: Andon cord, andon light, andon board, stop the line, pull the cord
part_of: topic_quality_at_source
phase: Control
is_a: jidoka
related: visual_management, case_amazon_andon, case_virginia_mason
:::
### How it works at Toyota (classic description)
1. An operator pulls the andon cord on detecting a problem (a defect, a missing part, falling behind).
2. A light shows the station and the team leader comes immediately.
3. If the problem can be fixed within the cycle, the leader resets the cord and the line keeps moving. If not, the line stops at the end of the cycle (fixed-position stop) until it is resolved.

**Cultural requirement:** pulling the cord must be **welcomed**. Leaders thank the operator. If people are blamed for stopping, the andon falls silent and problems are hidden.

### Beyond manufacturing
Customer-service andons that let agents stop the sale of a defective product ([[case_amazon_andon]]); hospital "patient safety alerts" that let any staff member halt a process ([[case_virginia_mason]]); software "stop-the-build" on failed tests.

::: node source_inspection
name: Source Inspection
type: Concept
summary: Shingo's concept of inspecting for the conditions and errors that cause defects (at the source, before the defect is created) rather than inspecting products afterward. It is contrasted with judgment inspection (sorting) and informative inspection (feedback after the fact).
aliases: Inspection at source, source inspection, judgment inspection, informative inspection, self-check, successive check
part_of: topic_quality_at_source
developed_by: person_shingo
related: poka_yoke, zero_quality_control, appraisal_costs
:::
| Inspection type | What it does | Effect on defects |
|---|---|---|
| **Judgment** inspection | Separates good from bad after production | Finds defects; does not reduce them |
| **Informative** inspection | Feeds information back to correct the process: statistical (SPC), **successive check** (the next operator checks), **self-check** | Reduces defects, but after at least one occurs |
| **Source** inspection | Checks the conditions or errors *before* processing, such as the correct part and setting | Prevents defects from occurring |

The ideal is source inspection with 100% coverage by poka-yoke and immediate feedback, which is Shingo's [[zero_quality_control|Zero Quality Control]].

::: node zero_quality_control
name: Zero Quality Control (ZQC)
type: Concept
summary: Shigeo Shingo's approach to achieving zero defects by combining source inspection, 100% inspection by inexpensive poka-yoke devices, and immediate feedback and action, rather than relying on statistical sampling.
aliases: ZQC, zero defects Shingo
part_of: topic_quality_at_source
developed_by: person_shingo
uses: source_inspection, poka_yoke
related: crosby_absolutes, acceptance_sampling
:::
From Shingo's book *Zero Quality Control: Source Inspection and the Poka-yoke System* (Japanese 1985; English 1986).

**Argument:** sampling inspection (and even SPC) accepts that some defects occur. 100% automatic checking of the *conditions* with cheap devices stops defects before they happen.

**Reconciling with Six Sigma:** use SPC and DOE to make processes capable and understand the Xs. Use ZQC and poka-yoke to stop the residual human errors that statistics cannot predict.

<!-- ========================================================= TPM & SETUP -->
::: node tpm
name: Total Productive Maintenance (TPM)
type: Methodology
summary: A company-wide approach to maximizing equipment effectiveness by involving everyone, from operators to management, in maintaining and improving equipment. It aims at zero breakdowns, zero defects and zero accidents, and is structured around pillars such as autonomous and planned maintenance and measured by OEE.
aliases: TPM, total productive maintenance, 8 pillars of TPM
part_of: topic_tpm_setup
developed_by: person_nakajima
uses: oee, autonomous_maintenance, planned_maintenance, five_s
reduces: six_big_losses
related: reliability, mtbf
bok: ASQ CSSBB VIII.B.1
:::
### The eight pillars (classic JIPM model, on a 5S foundation)
1. **Autonomous maintenance** (jishu hozen): operators clean, inspect, lubricate and tighten ([[autonomous_maintenance]]).
2. **Planned maintenance:** preventive and predictive maintenance by the maintenance team ([[planned_maintenance]]).
3. **Focused improvement** (kobetsu kaizen): cross-functional teams attack specific losses.
4. **Quality maintenance:** set and maintain equipment conditions for zero defects.
5. **Early equipment management:** design new equipment for maintainability and reliability.
6. **Training and education.**
7. **Safety, health and environment.**
8. **TPM in administration** (office TPM).

Seiichi Nakajima and the Japan Institute of Plant Maintenance (JIPM) developed TPM in Japan in the 1970s. The JIPM's PM Prize recognizes excellence in it.

::: node oee
name: Overall Equipment Effectiveness (OEE)
type: Metric
summary: A measure of how effectively equipment is used during planned production time, OEE = Availability × Performance × Quality. It summarizes losses from downtime, speed and defects. 85% is a commonly cited "world-class" benchmark for discrete manufacturing.
aliases: OEE, overall equipment effectiveness, TEEP
part_of: topic_tpm_setup
measures: tpm
uses: six_big_losses
related: throughput, constraint_bottleneck
bok: ASQ CSSBB VIII.B.1
requires: six_big_losses
phase: Measure, Control
:::
```formula
Availability = Run time / Planned production time
Performance  = (Ideal cycle time × Total count) / Run time
Quality      = Good count / Total count
OEE = A × P × Q  =  (Good count × Ideal cycle time) / Planned production time
TEEP = OEE × (Planned production time / All calendar time)
```
**Benchmarks:** about 90% A × 95% P × 99.9% Q ≈ **85%** is often quoted as world class (from early TPM literature). Many plants measure 40–60% when they first track OEE honestly.

**Use OEE wisely:** focus on **bottleneck** equipment (raising OEE on a non-constraint may just build inventory). Use the loss breakdown, not the single number. Don't compare OEE across different machines as a league table.

{{example:oee_example}}

::: node six_big_losses
name: Six Big Losses
type: Concept
summary: The six classic categories of equipment loss in TPM that reduce OEE: equipment failures and setup/adjustments (availability losses); idling and minor stops, and reduced speed (performance losses); process defects and reduced yield or start-up losses (quality losses).
aliases: 6 big losses, OEE losses
part_of: topic_tpm_setup
related: oee, tpm, smed
:::
| OEE factor | Loss | Examples | Countermeasures |
|---|---|---|---|
| Availability | 1. Equipment failure (breakdowns) | Motor failure, tool breakage | Planned and autonomous maintenance, RCA |
| Availability | 2. Setup and adjustments | Changeovers, warm-up, trial runs | [[smed]] |
| Performance | 3. Idling and minor stops | Jams, sensor trips, blocked or starved < 5 min | Root-cause small stops, 5S, design fixes |
| Performance | 4. Reduced speed | Running below the ideal rate because of wear or quality fears | Restore the equipment, find and fix the reasons for slowing down |
| Quality | 5. Process defects | Scrap and rework in steady state | SPC, poka-yoke, DOE |
| Quality | 6. Reduced yield (start-up) | Scrap after a changeover until stable | Better setups, standard settings |

::: node autonomous_maintenance
name: Autonomous Maintenance (Jishu Hozen)
type: Tool
summary: The TPM pillar in which operators take ownership of the basic care of their equipment (cleaning, inspecting, lubricating, tightening and detecting early signs of deterioration), freeing skilled maintenance staff for planned and improvement work.
aliases: Jishu hozen, operator maintenance, AM, CILT
part_of: topic_tpm_setup
is_a: tpm
uses: five_s
related: planned_maintenance, visual_management
phase: Improve, Control
:::
### Typical seven steps
1. Initial cleaning (cleaning is inspection: tag the abnormalities).
2. Eliminate sources of contamination and hard-to-reach areas.
3. Draft cleaning, lubrication and inspection standards (CILT).
4. General inspection training.
5. Autonomous inspection.
6. Standardization (visual management of the equipment).
7. Autonomous management (continuous improvement).

**Visual aids:** match marks on bolts, lubrication-point colour codes, gauge zones in green and red, transparent covers.

::: node planned_maintenance
name: Planned (Preventive & Predictive) Maintenance
type: Tool
summary: Maintenance performed according to a plan rather than after failure: preventive maintenance at fixed time or usage intervals, and predictive (condition-based) maintenance triggered by monitored indicators such as vibration, temperature or oil analysis. It is managed with MTBF and MTTR data.
aliases: Preventive maintenance, PM, predictive maintenance, condition-based maintenance, RCM
part_of: topic_tpm_setup
is_a: tpm
related: mtbf, mttr, reliability, weibull_analysis
phase: Improve, Control
:::
| Strategy | Trigger | Best for |
|---|---|---|
| Breakdown (run-to-failure) | Failure | Cheap, non-critical, redundant items |
| **Preventive** (time / usage) | Calendar or counter | Items with predictable wear-out (Weibull β > 1) |
| **Predictive** (condition-based) | Measured condition crosses a threshold | Critical rotating equipment, expensive failures |
| Reliability-centred maintenance (RCM) | A structured analysis chooses the strategy per failure mode | Complex, safety-critical assets (aviation origin) |

**Key insight from reliability theory:** time-based replacement helps only for wear-out failure modes. For random failures (constant hazard, exponential), replacing a part early does not reduce the failure rate ([[weibull_analysis]]).

::: node smed
name: SMED (Single-Minute Exchange of Die)
type: Methodology
summary: Shigeo Shingo's method for reducing changeover (setup) time to under ten minutes ("single-digit minutes") by separating internal from external setup, converting internal to external activities, and streamlining everything that remains.
aliases: SMED, quick changeover, setup reduction, single minute exchange of dies, changeover reduction
part_of: topic_tpm_setup
phase: Improve
developed_by: person_shingo
reduces: waste_waiting, waste_inventory
related: batch_size_reduction, heijunka, case_shingo_smed_press, case_f1_pitstops, case_southwest_turn
bok: ASQ CSSBB VII.B.2
:::
### Definitions
- **Changeover time:** from the last good part of the previous product to the first good part of the next, at full speed.
- **Internal setup:** can only be done while the machine is stopped.
- **External setup:** can be done while the machine is running.

### Shingo's stages
0. **Observe and record** the current changeover (video, element times).
1. **Separate** internal from external: prepare tools, materials and information *before* stopping (checklists, carts). This alone often cuts changeover time by 30–50%.
2. **Convert** internal to external: pre-heat dies, pre-set tools, use standardized die heights, intermediate jigs.
3. **Streamline** the rest: functional clamps (one-turn, quarter-turn, quick couplings), eliminate adjustments (fixed stops, locating pins), parallel operations (two people), standard work for the changeover.

### Example (illustrative press changeover)
| Phase | Time |
|---|---|
| Baseline | 90 min (40 min searching for and fetching tools and dies) |
| After separating external tasks (pre-staged cart) | 52 min |
| After converting (pre-heated die, standardized heights) | 31 min |
| After streamlining (quick clamps, locating pins, 2-person standard work) | 9 min |

**Why it matters:** short changeovers make small batches economical ([[batch_size_reduction]]), enable [[heijunka]], cut inventory and lead time, and add capacity at bottlenecks. See [[case_shingo_smed_press]].

<!-- ========================================================== LEAN METHODS -->
::: node kaizen
name: Kaizen
type: Principle
summary: Japanese for "change for the better": continuous, incremental improvement involving everyone, every day, using simple PDCA problem solving. It improves standards step by step rather than through large one-time changes.
aliases: Continuous improvement, CI, daily kaizen, kaizen culture
part_of: topic_lean_methods
developed_by: person_imai
uses: pdca, standard_work
contrasts_with: kaikaku
related: kaizen_event, quality_circles, respect_for_people
bok: ASQ CSSBB VII.B.3
:::
### Elements of a kaizen culture
- Standards exist, and everyone knows that the job includes **doing the work and improving the work**.
- Problems are surfaced (andon, visual management) and treated as treasures, not failures.
- Small ideas are implemented quickly by the people who had them, with supervisor support. Big ideas go into projects.
- Leaders coach problem solving ([[a3_report|A3]]) and recognize improvement.

**Masaaki Imai** brought the term to Western audiences with *Kaizen* (1986).

**Kaizen vs DMAIC:** kaizen covers the many small improvements. DMAIC covers the few complex, data-heavy problems. A healthy system has both.

::: node kaizen_event
name: Kaizen Event (Rapid Improvement Event)
type: Methodology
summary: A focused, short (typically 3–5 days) improvement workshop in which a dedicated cross-functional team analyzes a specific process area, implements changes on the spot, and standardizes the new method. It is preceded by preparation and followed by a 30-day follow-up.
aliases: Kaizen blitz, rapid improvement event, RIE, kaizen workshop, kaizen burst
part_of: topic_lean_methods
phase: Improve
is_a: kaizen
uses: value_stream_map, standard_work, five_s, smed
related: choosing_a_methodology, kaikaku
bok: ASQ CSSBB VII.B.3
:::
### Typical structure
| Phase | Activities |
|---|---|
| **Preparation (2–4 weeks before)** | Charter (scope, targets), baseline data, team (6–10 people incl. operators), logistics, management briefing |
| **Day 1** | Training; walk the process; document the current state (time studies, spaghetti, VSM segment) |
| **Day 2** | Analyze waste and root causes; generate ideas; select countermeasures |
| **Day 3** | Implement: move equipment, build fixtures, trial new standard work |
| **Day 4** | Refine, measure results, document standard work, train others |
| **Day 5** | Report-out to leadership; celebrate; 30-day action list |
| **Follow-up (30–90 days)** | Complete open actions, audit sustainment, measure results |

**Typical targets:** reduce changeover by 50%+, cut lead time and WIP, free floor space, improve productivity.

**Pitfalls:** "event tourism" without sustainment; events not linked to value-stream priorities; no follow-up; using events for problems that need statistical analysis (use DMAIC instead).

::: node kaikaku
name: Kaikaku
type: Concept
summary: Radical, transformational improvement, as opposed to incremental kaizen, for example completely relocating equipment into cells, redesigning a process from scratch, or introducing a new production system. It is often management-led and fast.
aliases: Radical improvement, breakthrough improvement, kaikaku
part_of: topic_lean_methods
contrasts_with: kaizen
related: business_process_reengineering, three_p, dfss
:::
**Kaikaku + kaizen:** a kaikaku creates a new baseline (for example converting a process village to cells), and kaizen then steadily improves it. Both are needed. Pure kaizen can get stuck in a fundamentally poor design, and pure kaikaku without kaizen decays.

::: node a3_report
name: A3 Report (A3 Problem Solving)
type: Tool
summary: Toyota's structured problem-solving and communication format that fits a whole PDCA story on one A3-size sheet: background, current condition, goal, root-cause analysis, countermeasures, implementation plan and follow-up. It is used for problem solving, proposals and status reports, and as a coaching tool.
aliases: A3, A3 thinking, A3 problem solving, A3 report
part_of: topic_lean_methods
phase: Define, Analyze, Improve, Control
uses: pdca, five_whys
related: dmaic, eight_d, kaizen
:::
### Typical layout (problem-solving A3)
| Left side (Plan) | Right side (Do-Check-Act) |
|---|---|
| 1. **Background:** why this matters (business context) | 5. **Countermeasures:** linked to the root causes |
| 2. **Current condition:** facts, data, a process diagram, the gap | 6. **Implementation plan:** what, who, when |
| 3. **Goal / target:** measurable | 7. **Follow-up / check:** results vs target; next steps; standardize and spread (yokoten) |
| 4. **Root-cause analysis:** 5 Whys, fishbone, data | |

### Why it works
- One page forces **clarity and brevity**. The thinking matters more than the format.
- Writing an A3 is a **dialogue**: the author takes it to the people affected and to a mentor, and revises it (catchball, [[nemawashi]]).
- John Shook's *Managing to Learn* (2008) describes the A3 as Toyota's way of developing problem solvers.

**Other A3 types:** proposal A3, status A3, strategy (hoshin) A3.

::: node value_stream_map
name: Value Stream Map (VSM)
type: Tool
summary: A Lean mapping tool that shows the material and information flows needed to bring a product family from supplier to customer, with process data (cycle time, changeover, uptime), inventory and a timeline comparing total lead time with value-added time. It is used to design a leaner future state.
aliases: VSM, value stream mapping, current state map, future state map, Learning to See
part_of: topic_lean_methods
phase: Define, Measure, Analyze, Improve
developed_by: org_lei
uses: takt_time, lead_time, process_cycle_efficiency
related: process_mapping, sipoc, eight_wastes, kaizen_event
bok: ASQ CSSBB V.A.2 · IASSC 2.1
requires: process_mapping, lead_time, takt_time
:::
### Building the current-state map (Rother & Shook, *Learning to See*, 1998)
1. Choose one **product family** (similar processing steps).
2. Draw the **customer** (demand, takt) in the top right and the **supplier** in the top left.
3. Walk the actual flow from shipping back upstream. Draw **process boxes** with **data boxes**: cycle time (C/T), changeover (C/O), uptime, operators, batch size, scrap.
4. Draw the **inventory triangles** with quantities, and convert them to days (inventory ÷ daily demand).
5. Draw the **information flow:** production control, forecasts, schedules, push arrows vs kanban.
6. Draw the **timeline** at the bottom: waiting days (from inventory) vs processing times. Sum them to get **lead time** and **VA time**, and compute PCE.

### Example timeline summary
| Inventory before | Days | Process | C/T |
|---|---|---|---|
| Raw steel | 5.0 | Stamping | 1 s |
| Stamped parts | 4.6 | Welding | 39 s |
| Welded | 1.1 | Assembly 1 | 62 s |
| Sub-assemblies | 1.6 | Assembly 2 | 40 s |
| Finished goods | 2.7 | Ship | – |
| **Lead time** | **15 days** | **VA time** | **142 s** |

### Future-state questions
What is the takt? Where can we use continuous flow? Where do we need supermarkets? Which single point do we schedule (the pacemaker)? How do we level the mix? Which improvements are needed (the **kaizen bursts**, starburst icons)?

### Common icons
Process box · data box · inventory triangle · push arrow (striped) · supermarket (E-shape) · kanban post · FIFO lane · truck shipment · electronic and manual information arrows · timeline · kaizen burst.

::: node genchi_genbutsu
name: Genchi Genbutsu (Go and See)
type: Principle
summary: Toyota's principle of going to the actual place to see the actual situation for yourself, rather than relying on reports or assumptions, so that decisions rest on first-hand understanding of facts. It is closely related to the three "gen": genba (real place), genbutsu (real thing) and genjitsu (real facts).
aliases: Go and see, genchi gembutsu, three gen, sangen
part_of: topic_lean_methods
related: gemba_walk, toyota_way, root_cause_analysis
:::
Principle 12 of [[toyota_way|Liker's Toyota Way]]. **In practice:** a Black Belt investigating a defect goes to the line, looks at the defective parts, talks with the operators and watches the process, before opening a spreadsheet. Many "data" problems (wrong definitions, workarounds, unrecorded steps) are discovered only this way.

::: node hansei
name: Hansei (Reflection)
type: Concept
summary: Japanese for "self-reflection": an honest look at what went wrong (and right), acknowledging one's own role and committing to improve. It is a core part of Toyota's learning culture, used at project milestones and annual planning.
aliases: Hansei, reflection, hansei-kai
part_of: topic_lean_methods
related: lessons_learned, pdca, hoshin_kanri
:::
At Toyota, even successful projects get a hansei meeting, because there is always something to improve. It is the cultural basis for [[lessons_learned|lessons-learned]] reviews and the annual reflection step of [[hoshin_kanri]]. The emphasis is on learning, not on blame.

::: node yokoten
name: Yokoten (Horizontal Deployment)
type: Concept
summary: Japanese for "across everywhere": sharing and spreading successful improvements and lessons learned laterally to other areas, lines, plants or products, so that each site copies and improves on what others learned.
aliases: Horizontal deployment, best practice sharing, yokoten
part_of: topic_lean_methods
related: solution_replication, lessons_learned, eight_d
:::
**How it works:** the original team documents the improvement (an A3), presents it to peer areas, and those teams **go and see** it and adapt it to their context. It is not a top-down copy-paste. Yokoten is also step D7 of [[eight_d|8D]] (preventing recurrence on similar products and processes) and the basis of project [[solution_replication|replication]].

::: node nemawashi
name: Nemawashi
type: Concept
summary: The practice of quietly laying the foundation for a decision by discussing a proposal informally and individually with all relevant stakeholders, gathering feedback and building consensus before the formal decision meeting. The term comes from preparing a tree's roots before transplanting it.
aliases: Consensus building, nemawashi
part_of: topic_lean_methods
related: catchball, stakeholder_analysis, consensus_decision_making, a3_report
:::
Principle 13 of the [[toyota_way]]: "make decisions slowly by consensus, considering all options; implement rapidly". **For Black Belts:** before a tollgate or a major change, walk the A3 around to each key stakeholder. Concerns surface early and are addressed, and the formal meeting becomes a confirmation rather than a battle.

::: node obeya
name: Obeya ("Big Room")
type: Tool
summary: A dedicated room where a cross-functional project team posts all key information (targets, schedules, problems, designs, status) visually on the walls and meets regularly. It speeds communication and decisions in complex projects.
aliases: Big room, war room, obeya room
part_of: topic_lean_methods
related: visual_management, critical_chain_project_management
phase: Control
:::
Associated with Toyota's product development, notably the first Prius programme in the 1990s. **Typical walls:** objectives and KPIs, schedule and milestones (with red/green status), problem boards (A3s), design or process status, customer feedback. Leaders walk the walls in regular stand-up meetings. Digital obeyas support distributed teams.

::: node three_p
name: 3P (Production Preparation Process)
type: Methodology
summary: A Lean method for designing new products and production processes from scratch. Cross-functional teams generate several alternative concepts (often seven), build quick physical mock-ups (cardboard, wood) and simulate the work, designing waste out before capital is committed.
aliases: 3P, production preparation process, try-storming
part_of: topic_lean_methods
related: dfss, kaikaku, cellular_manufacturing
:::
### Typical steps
Define the design objectives and takt → diagram the flow → find analogies in nature or other industries → draw and evaluate **seven alternatives** for each process → build mock-ups ("try-storming", with full-scale cardboard models of the cell) → simulate the operations with real people → select and refine → detailed design.

**Relation to DFSS:** both aim to "design it right". 3P emphasizes low-cost physical experimentation and flow. [[dfss|DFSS]] emphasizes VOC translation, statistics and robustness.

<!-- ================================================================= TOC -->
::: node theory_of_constraints
name: Theory of Constraints (TOC)
type: Methodology
summary: Eliyahu Goldratt's management philosophy that every system has at least one constraint limiting its performance toward its goal, and that improvement should focus on that constraint, through the five focusing steps, drum-buffer-rope scheduling, throughput accounting and the thinking processes.
aliases: TOC, theory of constraints, constraint management
part_of: topic_toc
phase: Analyze, Improve
developed_by: person_goldratt
uses: five_focusing_steps, drum_buffer_rope, throughput_accounting, toc_thinking_processes
related: constraint_bottleneck, systems_thinking, event_1984_the_goal
bok: ASQ CSSBB VII.B.4
:::
### Core ideas
- **The goal** of a for-profit company is to make money, now and in the future.
- **A chain is only as strong as its weakest link.** System output = constraint output.
- Local efficiency everywhere is not the goal. Non-constraints should run at the pace of the constraint, not at full utilization (which only builds inventory).
- Measures: **Throughput (T), Inventory/Investment (I), Operating Expense (OE)** ([[throughput_accounting]]).

### TOC and Lean Six Sigma
TOC tells you **where** to focus (the constraint). Lean removes **waste** at and around it. Six Sigma reduces **variation** that steals capacity at the constraint (scrap after the constraint wastes constraint time). Some practitioners call the combination TLS (TOC + Lean + Six Sigma).

::: node five_focusing_steps
name: Five Focusing Steps (POOGI)
type: Methodology
summary: Goldratt's process of ongoing improvement: (1) Identify the system's constraint; (2) Exploit it (get the most from it with existing resources); (3) Subordinate everything else to that decision; (4) Elevate the constraint (add capacity); (5) If the constraint has moved, go back to step 1, and do not let inertia become the constraint.
aliases: 5 focusing steps, POOGI, process of ongoing improvement
part_of: topic_toc
is_a: theory_of_constraints
related: constraint_bottleneck, drum_buffer_rope
:::
### Example: a heat-treatment furnace limits plant output
1. **Identify:** WIP piles up before the furnace, which runs 24/7 while other areas have idle time.
2. **Exploit:** never let it starve or idle (staggered breaks, a quality check *before* the furnace so no bad parts waste furnace time, optimized load mix, SMED on the furnace).
3. **Subordinate:** release work into the plant at the furnace's pace (drum-buffer-rope); upstream areas stop building inventory "to stay busy".
4. **Elevate:** add a second furnace or outsource some heat treatment, only after exploiting the first.
5. **Repeat:** now the constraint may be machining, or the market (sales). Start again.

**Key point:** steps 2 and 3 are cheap and often release large capacity before any investment is needed.

::: node drum_buffer_rope
name: Drum-Buffer-Rope (DBR)
type: Tool
summary: TOC's scheduling method. The constraint (drum) sets the pace; a time buffer before the constraint (and before shipping) protects it from upstream disruptions; and the rope releases raw material into the system only in step with the drum, which limits WIP.
aliases: DBR, simplified DBR, S-DBR, buffer management
part_of: topic_toc
is_a: theory_of_constraints
related: kanban, conwip, constraint_bottleneck
phase: Improve
:::
- **Drum:** a detailed schedule at the constraint only.
- **Buffer:** a time buffer (not just inventory). Work arrives at the constraint a planned time ahead of its scheduled start. **Buffer management** watches buffer penetration in green, yellow and red zones to expedite and to find recurring disruptions.
- **Rope:** material release = constraint schedule − buffer time.

**DBR vs kanban:** both are pull-like WIP control systems. DBR controls WIP for the whole system relative to one constraint, which suits unbalanced, high-variability environments. Kanban controls WIP link by link, which suits balanced, repetitive flow.

::: node throughput_accounting
name: Throughput Accounting
type: Concept
summary: TOC's management accounting using three measures: Throughput (T = sales revenue − totally variable costs), Investment or Inventory (I) and Operating Expense (OE), with net profit = T − OE and ROI = (T − OE)/I. Product mix decisions maximize throughput per unit of constraint time.
aliases: T I OE, throughput per constraint minute, TA
part_of: topic_toc
is_a: theory_of_constraints
related: profit_margins, constraint_bottleneck
:::
```formula
T = Sales − Totally variable costs (mainly materials)
Net profit = T − OE        ROI = (T − OE) / I        Productivity = T / OE
```
### Product mix example (constraint = machine X)
| Product | Price | Material | T per unit | Constraint minutes | **T per constraint minute** |
|---|---|---|---|---|---|
| A | $100 | $40 | $60 | 10 | **$6.0** |
| B | $70 | $30 | $40 | 4 | **$10.0** |

Traditional thinking ("A has higher margin") favours A. Throughput accounting shows that B earns $10 per minute of the scarce resource, versus $6 for A. Prioritize B up to its demand, then fill with A.

::: node constraint_bottleneck
name: Constraint & Bottleneck
type: Concept
summary: A constraint is anything that limits a system's performance relative to its goal. It may be physical (a bottleneck resource whose capacity is at or below demand), market (insufficient demand) or policy (rules, measures, behaviours). The bottleneck determines system throughput.
aliases: Bottleneck, constraint, bottleneck analysis, capacity constraint resource
part_of: topic_toc
related: theory_of_constraints, throughput, cycle_time, line_balancing, oee
bok: ASQ CSSBB VII.B.4
:::
### Finding the bottleneck
- WIP accumulates in front of it; downstream steps are starved.
- It has the highest utilization, or the longest cycle time relative to takt.
- Overtime and expediting concentrate there.
- In VSMs and yamazumi charts, the bar above takt.

### Goldratt's sayings
- *An hour lost at the bottleneck is an hour lost for the entire system.*
- *An hour saved at a non-bottleneck is a mirage.*

**Policy constraints** (batch-size rules, efficiency metrics that reward overproduction, monthly sales incentives that create end-of-month surges) are often the real limitations, and the cheapest to remove.

::: node toc_thinking_processes
name: TOC Thinking Processes
type: Tool
summary: Goldratt's logic tools for analyzing and changing complex systems: the current reality tree (find core problems), the evaporating cloud (resolve conflicts), the future reality tree (test solutions), the prerequisite tree (overcome obstacles) and the transition tree (plan actions). They answer what to change, what to change to, and how to cause the change.
aliases: Current reality tree, evaporating cloud, future reality tree, prerequisite tree, transition tree, CRT
part_of: topic_toc
is_a: theory_of_constraints
related: root_cause_analysis, interrelationship_digraph, triz
phase: Analyze, Improve
:::
| Question | Tool | Purpose |
|---|---|---|
| What to change? | **Current reality tree (CRT)** | Logic tree from undesirable effects (UDEs) down to a few core problems |
| What to change to? | **Evaporating cloud** | Expose the assumptions behind a conflict (A needs B and C; B needs D, C needs not-D) and break one |
| | **Future reality tree (FRT)** | Verify that the injection (solution) produces the desired effects without negative side effects |
| How to cause the change? | **Prerequisite tree** | Identify the obstacles and the intermediate objectives |
| | **Transition tree** | Detailed action plan with cause-effect logic |

The logic follows "if… then…" sufficiency and "in order to… we must…" necessity rules, checked with the Categories of Legitimate Reservation.

::: node critical_chain_project_management
name: Critical Chain Project Management (CCPM)
type: Methodology
summary: Goldratt's project management method (1997) that schedules around the resource-constrained critical chain, removes hidden safety from individual task estimates and pools it into project, feeding and resource buffers, discourages multitasking, and manages execution by buffer consumption.
aliases: CCPM, critical chain, buffer management, fever chart
part_of: topic_toc
is_a: theory_of_constraints
contrasts_with: critical_path_method
related: pert, project_pipeline
:::
### Ideas
- Individual task estimates include large safety margins, which are then wasted by **Parkinson's law** (work expands to fill the time), **student syndrome** (starting late), and the fact that early finishes are not passed on.
- **Cut the task estimates** (to about a 50% likelihood duration) and **aggregate the safety** into a **project buffer** at the end and **feeding buffers** where non-critical chains join the critical chain.
- The critical **chain** accounts for resource dependencies, not just task dependencies.
- **Avoid bad multitasking.** Switching between projects stretches all of them.
- Track a **fever chart:** % of the critical chain completed vs % of the buffer consumed (green, yellow, red zones).

**For LSS deployments:** limiting the number of active projects per belt (a WIP limit) and finishing projects before starting new ones applies the same logic to the [[project_pipeline]].
