<!-- domain: analyze -->
# Analyze Phase: root causes, FMEA, waste and variation

<!-- ================================================================= RCA -->
::: node root_cause_analysis
name: Root Cause Analysis (RCA)
type: Methodology
summary: A structured process for identifying the fundamental, controllable cause(s) of a problem (the cause which, if removed, prevents recurrence) rather than treating symptoms. It moves from generating possible causes to verifying them with data.
aliases: RCA, root cause, causal analysis
part_of: topic_rca
phase: Analyze
uses: five_whys, cause_effect_diagram, fault_tree_analysis, is_is_not_analysis, root_cause_verification
related: eight_d, hypothesis_testing
bok: ASQ CSSBB VI.D.2
:::
### Symptom → direct cause → root cause
- **Symptom:** a customer received the wrong part.
- **Direct (physical) cause:** the picker took a part from the wrong bin.
- **Contributing cause:** two look-alike parts are stored in adjacent bins with similar labels.
- **Root cause (system level):** there is no rule or poka-yoke for storing look-alike parts, and location assignment ignores similarity.

"Human error" is **never** an acceptable root cause. Ask *why* the system allowed the error ([[poka_yoke]]).

### Process
1. Define the problem precisely ([[problem_statement]], [[is_is_not_analysis]]).
2. Gather data and evidence (gemba, records, failed parts).
3. Generate possible causes ([[cause_effect_diagram]], [[five_whys]], [[fault_tree_analysis]], process analysis).
4. Narrow them down ([[cause_effect_matrix]], [[multivoting]], [[multi_vari_analysis]]).
5. **Verify** with data or experiments ([[root_cause_verification]]).
6. Define corrective actions that address the root cause, and confirm they work.

### Levels of cause (useful in safety and service)
**Physical** (what failed) · **human** (what people did or did not do) · **latent / organizational** (the policies, designs, incentives and training that allowed it). Lasting fixes target latent causes.

::: node five_whys
name: 5 Whys
type: Tool
summary: A questioning technique that repeatedly asks "why?" (typically about five times) to drill from a problem's symptom down to its root cause. It originated at Toyota and is credited to Sakichi Toyoda and popularized by Taiichi Ohno.
aliases: Five whys, why-why analysis, 5 why
part_of: topic_rca
phase: Analyze
developed_by: person_sakichi_toyoda, person_ohno
is_a: root_cause_analysis
related: cause_effect_diagram, tree_diagram, a3_report
bok: IASSC 2.1
:::
### Ohno's classic example (Toyota Production System, 1978)
1. *Why did the machine stop?* There was an overload and the fuse blew.
2. *Why was there an overload?* The bearing was not sufficiently lubricated.
3. *Why was it not lubricated sufficiently?* The lubrication pump was not pumping enough.
4. *Why was it not pumping enough?* The pump shaft was worn and rattling.
5. *Why was the shaft worn?* There was no strainer attached, and metal scrap got in.

**Countermeasure:** attach a strainer. Replacing the fuse or the pump shaft would only have treated symptoms.

### Doing it well
- Start from a precise problem statement, grounded in facts at the gemba.
- Each answer must be **factual and verifiable**, not a guess. Check it before asking the next "why".
- Branch when several causes contribute, which turns it into a why-why tree.
- Stop when you reach a cause you can control that would prevent recurrence. "Five" is a guide, not a rule.
- Ask "why did we not detect it?" too (the escape point), as in [[eight_d|8D]].

### Pitfalls
A single linear chain for a multi-causal problem · stopping at "operator error" · answers driven by opinion or politics · different people reaching different "root causes" from the same start (low repeatability) · no data verification.

::: node cause_effect_diagram
name: Cause-and-Effect (Fishbone / Ishikawa) Diagram
type: Tool
summary: A diagram that organizes possible causes of a problem (the effect, at the fish's head) into major categories such as the 6Ms (Man, Machine, Method, Material, Measurement, Mother Nature), branching into sub-causes. It is one of the seven basic quality tools.
aliases: Fishbone diagram, Ishikawa diagram, C&E diagram, 6M diagram, herringbone
part_of: topic_rca
phase: Analyze, Measure
developed_by: person_ishikawa
is_a: seven_basic_quality_tools
uses: brainstorming
feeds: cause_effect_matrix, root_cause_verification
related: five_whys, affinity_diagram
bok: IASSC 2.1 · ASQ CSSBB VI.D.2
:::
### Category sets
| Context | Categories |
|---|---|
| Manufacturing (6M) | Man/People, Machine, Method, Material, Measurement, Mother Nature (Environment). Sometimes Management or Money is added |
| Service (4P) | Policies, Procedures, People, Plant/Equipment |
| Service (4S) | Surroundings, Suppliers, Systems, Skills |
| Marketing (8P) | Product, Price, Place, Promotion, People, Process, Physical evidence, Productivity |

### Steps
1. Write the effect (a specific, measurable problem) in the head.
2. Draw the main bones with the categories.
3. Brainstorm causes under each category. For each cause, ask "why does this happen?" to add sub-branches.
4. Review for completeness; mark the causes that data could test.
5. Prioritize the likely causes ([[multivoting]], [[cause_effect_matrix]]) and plan verification.

### Example (text form): effect = "Solder bridges on PCB assembly"
```text
Machine:     stencil worn; reflow profile drift; squeegee pressure varies
Method:      paste print speed set too high; no stencil cleaning frequency
Material:    paste viscosity varies by lot; pad design spacing tight (design)
Man:         new operators on night shift; inconsistent manual touch-up
Measurement: SPI inspection threshold too lax; AOI false-call fatigue
Environment: humidity changes paste slump; temperature in print area
```
**Remember:** a fishbone lists *hypotheses*, not facts. Its value is completeness and team alignment. Verification comes next. The tool was developed and popularized by Kaoru Ishikawa in Japanese industry (first used in the 1940s and widely spread from the 1960s).

::: node cause_effect_matrix
name: Cause-and-Effect Matrix (XY Matrix)
type: Tool
summary: A prioritization matrix that rates how strongly each process input (X) relates to each customer-weighted output (Y). The weighted totals rank the inputs, so the team knows which Xs to analyze, measure or include in the FMEA first.
aliases: C&E matrix, XY matrix, X-Y diagram, cause and effect matrix
part_of: topic_rca
phase: Measure, Analyze
is_a: matrix_diagram
uses: y_equals_f_x
feeds: fmea, data_collection_plan
related: cause_effect_diagram, prioritization_matrix
bok: IASSC 2.1
:::
### How to build it
1. List the key outputs (Ys / CTQs) across the top and give each an importance weight (1–10).
2. List the process inputs (Xs) down the side, from the process map and fishbone.
3. Rate each X–Y relationship: 0 none, 1 weak, 3 moderate, 9 strong.
4. Score(X) = Σ (importance(Y) × rating(X,Y)). Sort descending (a Pareto of the Xs).

### Example: injection molding
| Input X | Dimension (10) | Flash (7) | Short shot (8) | Score |
|---|---|---|---|---|
| Melt temperature | 9 | 3 | 9 | 90 + 21 + 72 = **183** |
| Hold pressure | 9 | 9 | 3 | 90 + 63 + 24 = **177** |
| Mold temperature | 3 | 1 | 3 | 30 + 7 + 24 = 61 |
| Resin moisture | 1 | 0 | 3 | 10 + 0 + 24 = 34 |
| Operator | 1 | 0 | 0 | 10 |

Melt temperature and hold pressure go first into the FMEA, the data collection plan and the DOE.

::: node fault_tree_analysis
name: Fault Tree Analysis (FTA)
type: Tool
summary: A top-down, deductive analysis that starts from an undesired top event and uses logic gates (AND, OR) to model the combinations of lower-level faults and basic events that can cause it. It identifies minimal cut sets and allows the probability of the top event to be calculated.
aliases: FTA, fault tree
part_of: topic_rca
phase: Analyze, Improve
is_a: tree_diagram
related: fmea, reliability_block_diagram, multiplication_rule, addition_rule
bok: ASQ CSSBB VI.D.2
:::
### Building blocks
- **Top event:** the undesired outcome (for example "patient receives wrong medication").
- **OR gate:** the output occurs if *any* input occurs. For independent rare events, P ≈ Σ pᵢ (exactly 1 − Π(1 − pᵢ)).
- **AND gate:** the output occurs only if *all* inputs occur. For independent events, P = Π pᵢ.
- **Basic events:** component failures and human errors with probabilities.
- **Minimal cut set:** the smallest combination of basic events that causes the top event. Single-event cut sets are single points of failure.

### Example
Top event: "pump system delivers no flow" = OR(power failure p = 0.001, controller failure p = 0.002, AND(pump A fails 0.02, pump B fails 0.02)).
- P(both pumps) = 0.02 × 0.02 = 0.0004.
- P(top) ≈ 0.001 + 0.002 + 0.0004 = **0.0034**.

The redundant pumps contribute little. The single-point controller and power supply dominate, so that is where to add redundancy.

**History:** fault tree analysis was developed at Bell Telephone Laboratories in the early 1960s for the US Air Force's Minuteman missile launch-control system. It was later adopted widely in aerospace and nuclear safety.

**FTA vs FMEA:** FTA is **top-down** (one effect → many causes, including combinations). FMEA is **bottom-up** (each component or step → its effects). They complement each other ([[fmea]]).

::: node is_is_not_analysis
name: Is / Is Not Analysis
type: Tool
summary: A problem-specification technique (from Kepner-Tregoe problem analysis) that contrasts where, when, what and how much the problem IS observed with where it logically could be but IS NOT. The distinctions and changes point toward the true cause.
aliases: Is-Is Not, Kepner-Tregoe problem analysis, KT analysis, problem specification
part_of: topic_rca
phase: Define, Analyze
related: problem_statement, eight_d, root_cause_verification
:::
### Template
| Dimension | IS | IS NOT (but could be) | Distinction | Change? |
|---|---|---|---|---|
| **What** (object / defect) | Cracks in housing model B | Model A (same line) | B has thinner wall at boss | New mold insert for B in March |
| **Where** (location) | At screw boss #2 | Bosses #1, #3 | #2 is near the gate | – |
| **When** (first seen / pattern) | Since 14 March, mostly 1st hour of shift | Before March; rest of shift | Mold is cold at start-up | Insert change on 12 March |
| **Extent** (how many / trend) | 3.5% of B | > 5%; increasing | – | – |

**Likely cause:** the new insert plus a cold mold at start-up causes weak weld lines at boss #2.

**Test each candidate cause:** does it explain every IS **and** every IS NOT? A good candidate explains all the facts. Then verify it experimentally (run a warm mold vs a cold mold).

::: node eight_d
name: 8D Problem Solving
type: Methodology
summary: Ford's Eight Disciplines method for team-based problem solving and corrective action: prepare, form the team, describe the problem, contain it, find and verify root causes, choose and implement permanent corrective actions, prevent recurrence, and recognize the team. It is widely required in automotive and aerospace supply chains.
aliases: 8D, Eight Disciplines, Global 8D, TOPS
part_of: topic_rca
phase: Analyze, Improve, Control
is_a: root_cause_analysis
uses: is_is_not_analysis, five_whys, cause_effect_diagram
related: dmaic, choosing_a_methodology, pdca
:::
| Discipline | Content |
|---|---|
| **D0** Prepare | Emergency response actions; decide whether 8D is warranted |
| **D1** Team | Cross-functional team with product and process knowledge |
| **D2** Describe the problem | 5W2H, [[is_is_not_analysis|Is/Is Not]], quantified |
| **D3** Interim containment | Protect the customer now: sort, 100% inspection, quarantine |
| **D4** Root cause & escape point | Why it **occurred** and why it **was not detected**; verified |
| **D5** Permanent corrective actions | Choose and verify that they work without side effects |
| **D6** Implement & validate | Implement, remove containment, monitor |
| **D7** Prevent recurrence | Update systems: FMEA, control plan, standards, similar products (yokoten) |
| **D8** Recognize the team | Congratulate, capture lessons |

Ford introduced it in 1987 as "Team Oriented Problem Solving" (TOPS).

**8D vs DMAIC:** 8D is driven by **customer complaints** and emphasizes **containment** and escape points. DMAIC is driven by **chronic performance gaps** and emphasizes **measurement and statistical analysis**. A complex D4 can contain a mini-DMAIC.

::: node shainin_methods
name: Shainin System (Red X)
type: Methodology
summary: Dorian Shainin's statistical engineering approach that finds the dominant cause of variation (the "Red X") by progressively eliminating families of causes, comparing the best and worst units with few samples, using clue-generation tools such as multi-vari, components search and paired comparisons.
aliases: Red X, Shainin, components search, paired comparisons, B vs C, BOB WOW
part_of: topic_rca
phase: Analyze
developed_by: person_shainin
uses: multi_vari_analysis
related: design_of_experiments, families_of_variation
:::
### Key ideas
- **Pareto of causes of variation:** one dominant cause (Red X) usually explains most of the variation, with a second (Pink X) and a third (Pale Pink X).
- **Talk to the parts:** compare **BOB** (best of best) and **WOW** (worst of worst) units instead of guessing.
- **Progressive search:** eliminate whole families of causes with few samples.

### Main tools
| Tool | Use |
|---|---|
| Multi-vari | Which family (positional, cyclical, temporal) holds the Red X? ([[multi_vari_analysis]]) |
| Components search | Disassemble and swap components between BOB and WOW assemblies to see which component carries the problem |
| Paired comparisons | Compare several BOB/WOW pairs on many characteristics; rank-based end-count tests |
| Variables search | Screen 5–20 suspect variables efficiently with BOB/WOW settings |
| B vs C | Confirm a "Better" vs "Current" process with very small samples (for example 3 vs 3, all B better than all C) |
| Full factorial | Characterize the interactions among the few remaining variables |

**Note:** the Shainin System is proprietary (Shainin LLC), and statisticians debate some of its tools. Its BOB/WOW contrast thinking is very practical for complex assembled products.

::: node root_cause_verification
name: Root Cause Verification
type: Tool
summary: Confirming with evidence that a suspected cause actually drives the problem: statistical tests on stratified data, correlation over time, designed experiments, and switching the problem on and off by removing and reintroducing the cause. Without verification, "root causes" are opinions.
aliases: Cause verification, validate root cause, verify X
part_of: topic_rca
phase: Analyze
uses: hypothesis_testing, design_of_experiments, scatter_diagram, stratification
related: root_cause_analysis, correlation_vs_causation
bok: ASQ CSSBB VI.D.2
:::
### Levels of evidence (weakest → strongest)
1. Team opinion or vote. This is a hypothesis only.
2. **Graphical association:** stratified box plots, a scatter plot, a Pareto by X.
3. **Statistical test** on observational data (t-test, ANOVA, χ², regression), significant and practically large.
4. **Temporal association:** the problem started when X changed, and varies with X over time.
5. **Designed experiment / on-off test:** deliberately change X while holding the rest constant. The problem appears and disappears with X. This is the strongest evidence of causation.

### Checklist
- Does the cause explain the **magnitude** of the problem (for example 70% of the defects)?
- Does it explain **all the facts** (the Is/Is Not)?
- Is there a plausible **mechanism** (physics, process knowledge)?
- Has confounding been excluded (a third variable driving both)?

### Example
The suspected cause is resin moisture, which leads to splay defects. Data show splay at 8.1% for lots with moisture > 0.02% vs 0.9% below it (χ² p < 0.001). An on/off test follows: drying a wet lot to < 0.02% drops splay to 1.0%, and running deliberately undried resin brings it back to 7.5%. The cause is **verified**.

<!-- ================================================================ FMEA -->
::: node fmea
name: Failure Mode and Effects Analysis (FMEA)
type: Tool
summary: A structured, team-based, bottom-up risk analysis that, for each function or process step, identifies potential failure modes, their effects and causes, rates Severity, Occurrence and Detection, and prioritizes actions (by RPN or Action Priority) to reduce risk before failures reach the customer.
aliases: FMEA, failure mode and effects analysis, failure modes and effects analysis
part_of: topic_fmea
phase: Measure, Analyze, Improve, Control
uses: severity_rating, occurrence_rating, detection_rating, rpn, action_priority
feeds: control_plan
related: dfmea, pfmea, fault_tree_analysis, cause_effect_matrix, fmea_seven_step_approach, case_boeing_737max
bok: ASQ CSSBB VI.C · IASSC 2.1
requires: process_mapping, cause_effect_diagram
:::
### Types
[[dfmea|Design FMEA]] · [[pfmea|Process FMEA]] · FMEA-MSR (monitoring and system response, for diagnostics in vehicles) · system/concept FMEA · service and software FMEAs.

### Worksheet columns (classic form)
Item or process step → function / requirement → **failure mode** (how it fails) → **effect** (consequence for the customer) → **S** → **cause** (why it fails) → prevention controls → **O** → detection controls → **D** → **RPN / AP** → recommended actions → owner and date → actions taken → new S/O/D.

### Example (PFMEA, wheel assembly, illustrative ratings)
| Step / function | Failure mode | Effect | S | Cause | Prevention | O | Detection | D | RPN |
|---|---|---|---|---|---|---|---|---|---|
| Torque 5 wheel nuts to 140 Nm | Nut under-torqued | Wheel can loosen → loss of control | 10 | Wrong program selected on nutrunner | Program auto-selected from VIN scan | 3 | Nutrunner torque/angle monitoring, line stop on NOK | 2 | 60 |
| | Nut missing | Same | 10 | Operator skips a nut | Socket tray light guide | 4 | Nutrunner counts 5 OK cycles before release | 2 | 80 |
| | Cross-threaded nut | Stud damage, loosening | 10 | Nut started at an angle | Nut-runner with soft start | 4 | Final visual check | 8 | 320 |

The third row has the highest RPN, and weak detection given severity 10, so it is the priority. Actions: add angle monitoring to detect cross-threading (D → 3) and a guided nut start (O → 2).

### Rules
- **Severity first:** a severity of 9–10 needs attention whatever its RPN.
- Reduce **occurrence** by changing the design or process (prevention), and **detection** by better controls. Severity changes only with design changes.
- An FMEA is a **living document**: update it after changes, field failures and projects. It is the basis of the [[control_plan]].
- History: FMEA originated in US military procedures in the late 1940s (MIL-P-1629), was used in the 1960s aerospace programmes, and was adopted in the automotive industry in the 1970s.

::: node dfmea
name: Design FMEA (DFMEA)
type: Tool
summary: An FMEA of a product design that analyzes how design characteristics could fail to deliver intended functions (wrong dimensions, materials, tolerances, interfaces) and what design controls (analysis, simulation, testing) prevent or detect these failures before release.
aliases: DFMEA, design FMEA
part_of: topic_fmea
phase: Improve
is_a: fmea
related: pfmea, dfss, p_diagram, design_review
:::
- **Scope:** systems, subsystems and components, defined with block or boundary diagrams and [[p_diagram|P-diagrams]].
- **Typical causes:** inadequate tolerances, wrong material, insufficient strength margin, interface mismatch, software logic errors.
- **Prevention controls:** design rules, standards, simulation (FEA), robust design. **Detection controls:** design verification tests, prototypes, DV/PV testing.
- **Assumption:** the product will be manufactured to specification. Manufacturing failures belong in the [[pfmea|PFMEA]].
- Key outputs: special characteristics (critical and significant) that are passed to the PFMEA and the [[control_plan]].

::: node pfmea
name: Process FMEA (PFMEA)
type: Tool
summary: An FMEA of a manufacturing, assembly or service process that analyzes how each process step could fail to meet its requirements, the effects on downstream operations and customers, the causes (the 6Ms), and the process controls that prevent or detect them.
aliases: PFMEA, process FMEA
part_of: topic_fmea
phase: Measure, Analyze, Improve, Control
is_a: fmea
feeds: control_plan
related: dfmea, process_mapping, poka_yoke
:::
- **Input:** the process flow diagram, the special characteristics from the DFMEA, historical defects, the [[cause_effect_matrix|C&E matrix]].
- **Effects** are considered at three levels: the plant (scrap, rework), the next customer (assembly problems) and the end user.
- **Assumption:** the design is correct (it is analyzed in the [[dfmea|DFMEA]]).
- **Output:** a prioritized list of process improvements (often [[poka_yoke|mistake-proofing]]) and the content of the [[control_plan|control plan]]. Every high-risk cause needs a control in the control plan.
- **Service example:** a hospital medication-administration PFMEA (steps: prescribe → transcribe → dispense → administer → monitor) is a classic healthcare application.

::: node severity_rating
name: Severity (S)
type: Metric
summary: The FMEA rating (typically 1–10) of the seriousness of a failure effect for the customer. 9–10 means safety or regulatory noncompliance; 1 means no discernible effect. Severity can only be reduced by changing the design or process to remove the effect.
aliases: Severity rating, S rating
part_of: topic_fmea
is_a: fmea
related: occurrence_rating, detection_rating
phase: Analyze, Improve, Control
:::
| Rating | Typical criterion (generic) |
|---|---|
| 10 | Affects safe operation or regulatory compliance **without warning** |
| 9 | Safety or regulatory effect **with warning** |
| 7–8 | Loss or degradation of primary function; customer very dissatisfied |
| 4–6 | Loss or degradation of secondary function; customer dissatisfied / annoyed |
| 2–3 | Minor effect (appearance, noise) noticed by some customers |
| 1 | No discernible effect |

Rate the **worst credible effect** of the failure mode. Use the scale tables agreed in the organization or customer handbook (for example AIAG-VDA).

::: node occurrence_rating
name: Occurrence (O)
type: Metric
summary: The FMEA rating (typically 1–10) of how likely a cause is to occur, considering the effectiveness of prevention controls. It is based on failure data, process capability or experience; 1 means extremely unlikely or prevented.
aliases: Occurrence rating, O rating, likelihood
part_of: topic_fmea
is_a: fmea
related: severity_rating, detection_rating, cpk
phase: Analyze, Improve, Control
:::
### Example scale (in the style of the AIAG FMEA 4th edition PFMEA, 2008)
| Rating | Likelihood | Incidents |
|---|---|---|
| 10 | Very high | ≥ 1 in 10 |
| 9 | High | 1 in 20 |
| 8 | High | 1 in 50 |
| 7 | High | 1 in 100 |
| 6 | Moderate | 1 in 500 |
| 5 | Moderate | 1 in 2,000 |
| 4 | Moderate | 1 in 10,000 |
| 3 | Low | 1 in 100,000 |
| 2 | Low | ≤ 1 in 1,000,000 |
| 1 | Very low | Failure eliminated through preventive control |

The 2019 AIAG-VDA handbook rates occurrence mainly on the **type and effectiveness of prevention controls**, with incident rates as optional supporting data.

::: node detection_rating
name: Detection (D)
type: Metric
summary: The FMEA rating (typically 1–10) of how likely current detection controls are to detect the cause or failure mode before the product leaves the process or design stage. 10 means no detection; 1 means detection is certain, or the failure is prevented by design or mistake-proofing.
aliases: Detection rating, D rating, detectability
part_of: topic_fmea
is_a: fmea
related: severity_rating, occurrence_rating, poka_yoke, source_inspection
phase: Analyze, Improve, Control
:::
| Rating | Detection method (generic process example) |
|---|---|
| 10 | No detection control, or it cannot detect |
| 9 | Random audits only |
| 7–8 | Visual or manual inspection |
| 5–6 | Manual gauging; variables SPC with an operator reaction |
| 3–4 | Automated in-station gauging with automatic stop or quarantine |
| 2 | Error detection at the source, preventing the defect from being made |
| 1 | Error-proofed by design: the failure mode cannot occur or cannot pass |

**Insight:** 100% visual inspection is typically only about 80–90% effective, because of fatigue and look-alikes. It is a weak control, which is why mistake-proofing ([[poka_yoke]]) is preferred.

::: node rpn
name: Risk Priority Number (RPN)
type: Metric
summary: The traditional FMEA prioritization metric, RPN = Severity × Occurrence × Detection (range 1–1000). It is simple but flawed: different risk profiles can share the same RPN, and it under-weights severity. The AIAG-VDA approach replaces it with Action Priority.
aliases: RPN, risk priority number, S x O x D
part_of: topic_fmea
is_a: fmea
uses: severity_rating, occurrence_rating, detection_rating
contrasts_with: action_priority
requires: severity_rating, occurrence_rating, detection_rating
phase: Analyze, Improve, Control
:::
```formula
RPN = S × O × D
```
### Limitations
- **Same RPN, very different risk:** (S = 10, O = 2, D = 5) and (S = 2, O = 10, D = 5) both give 100. The first is a possible safety failure; the second is a frequent minor annoyance.
- The ratings are **ordinal**, so multiplying them is mathematically questionable. Only 120 distinct RPN values exist between 1 and 1000.
- **Thresholds** ("act if RPN > 100") encourage gaming the ratings just under the line.

### Good practice when RPN is still used
Address every S = 9–10 first. Then look at the combination of S and O (criticality). Then the RPN ranking. Always re-rate after actions to show the risk reduction.

::: node action_priority
name: Action Priority (AP)
type: Metric
summary: The AIAG-VDA (2019) FMEA prioritization method that assigns High, Medium or Low priority from a lookup table of Severity, Occurrence and Detection combinations, giving the most weight to severity, then occurrence, then detection. It replaces the RPN.
aliases: AP, action priority table, AIAG VDA AP
part_of: topic_fmea
is_a: fmea
uses: severity_rating, occurrence_rating, detection_rating
contrasts_with: rpn
related: fmea_seven_step_approach, aiag_vda_fmea_handbook
requires: rpn
phase: Analyze, Improve, Control
:::
| AP | Meaning |
|---|---|
| **High (H)** | Highest priority: the team **must** identify an action to improve prevention and/or detection, or justify and document why current controls are adequate |
| **Medium (M)** | The team **should** identify actions, or justify and document why the controls are adequate |
| **Low (L)** | The team **could** identify actions |

**Logic of the table:** severity dominates. High-severity effects (9–10) tend to be High priority unless occurrence is very low and detection very strong. With equal severity, a lower occurrence lowers the priority more than better detection does, reflecting "prevention before detection". Use the official tables in the handbook for actual ratings.

::: node fmeca
name: FMECA (Failure Mode, Effects & Criticality Analysis)
type: Tool
summary: An extension of FMEA, standardized in military and aerospace practice (MIL-STD-1629A), that adds a criticality analysis ranking failure modes by the combination of severity and probability of occurrence, either qualitatively (a criticality matrix) or quantitatively (failure-rate-based criticality numbers).
aliases: FMECA, criticality analysis, MIL-STD-1629A
part_of: topic_fmea
extends: fmea
related: reliability, fault_tree_analysis
phase: Analyze, Improve, Control
:::
- **Qualitative:** plot each failure mode on a **criticality matrix** (severity class I–IV vs probability level A–E). The upper-right items are critical.
- **Quantitative:** failure mode criticality C_m = β · α · λ_p · t, where β is the probability of the effect given the failure mode, α is the failure-mode ratio, λ_p is the part failure rate, and t is the operating time.
- **Used** where reliability data exist and consequences are severe: aerospace, defence, nuclear, medical devices.

::: node fmea_seven_step_approach
name: AIAG-VDA Seven-Step FMEA Approach
type: Methodology
summary: The harmonized 2019 FMEA method in seven steps: 1 Planning and preparation, 2 Structure analysis, 3 Function analysis, 4 Failure analysis, 5 Risk analysis, 6 Optimization, 7 Results documentation. Failure chains link effect, failure mode and cause across the structure levels.
aliases: 7-step FMEA, AIAG VDA FMEA steps, 5T
part_of: topic_fmea
developed_by: org_aiag
related: aiag_vda_fmea_handbook, action_priority, fmea
:::
| Step | Content |
|---|---|
| 1 Planning & preparation | Project scope and the "5Ts": inTent, Timing, Team, Tasks, Tools |
| 2 Structure analysis | System/process structure tree (for example process item → process step → work element 4M) |
| 3 Function analysis | Functions and requirements for each structure element |
| 4 Failure analysis | **Failure chain:** failure effect (higher level) ← failure mode (focus element) ← failure cause (lower level) |
| 5 Risk analysis | Current prevention and detection controls; rate S, O, D; derive the **AP** |
| 6 Optimization | Actions to reduce risk, with responsibilities and dates; re-rate |
| 7 Results documentation | Report to management and customer; knowledge base |

**Advantage over the old forms:** the structure and function analysis forces systematic, traceable failure chains, instead of a free-form brainstorm in a spreadsheet.

<!-- ========================================================== WASTE / GAP -->
::: node gap_analysis
name: Gap Analysis
type: Tool
summary: Comparing current performance with a desired state (target, benchmark, requirement, entitlement), quantifying the gap and decomposing it into contributing causes or components to focus improvement.
aliases: Performance gap, gap assessment
part_of: topic_waste_gap
phase: Define, Analyze
related: benchmarking, pareto_chart, goal_statement
bok: ASQ CSSBB VI.D.1
:::
### Steps
1. Define the desired state: the customer requirement, a benchmark, the theoretical entitlement or a strategic target.
2. Measure the current state (baseline).
3. Quantify the gap in absolute and relative terms.
4. **Decompose the gap:** which causes, segments or steps account for it? (Pareto, stratification, a waterfall / bridge chart.)
5. Prioritize and plan actions. Track the gap closure.

### Example
On-time delivery is 82% against a target of 95%, a gap of 13 points. A Pareto of the late-order reasons shows: missing materials 5.5 points, capacity overload on the paint line 3.9, credit holds 2.1, carrier delays 1.5. Fixing materials and paint addresses about 72% of the gap, which defines two projects.

::: node waste_analysis
name: Waste Analysis
type: Tool
summary: Systematically identifying, classifying (using the eight wastes and value-added vs non-value-added) and quantifying the waste in a process (time, cost, space, inventory) to prioritize Lean improvements.
aliases: Waste identification, muda analysis, VA/NVA analysis
part_of: topic_waste_gap
phase: Measure, Analyze
uses: eight_wastes, value_added_vs_nva, value_stream_map, spaghetti_diagram, time_study
related: process_cycle_efficiency, gap_analysis
bok: ASQ CSSBB VI.D.3
:::
### How to do it
1. Map the process at activity level ([[process_mapping]], [[value_stream_map]]).
2. For each step, classify it as **VA / BVA (necessary NVA) / NVA** ([[value_added_vs_nva]]) and tag the type of waste (TIMWOODS, [[eight_wastes]]).
3. Quantify time (touch time, wait time), distance ([[spaghetti_diagram]]), inventory (units, days), labour cost, defects.
4. Summarize: % VA time ([[process_cycle_efficiency|PCE]]) and a Pareto of waste by type and by cost.
5. Generate countermeasures: eliminate, combine, rearrange, simplify (ECRS).

### Example summary (purchase requisition, per request; 8-hour working days)
| Category | Time | Share of ≈ 2,427 working minutes |
|---|---|---|
| Value-added (specify, approve budget once, order) | 45 min | 1.9% |
| Necessary NVA (compliance check) | 30 min | 1.2% |
| Waiting in approval queues (3 sequential approvals) | 3.8 days (1,824 min) | 75% |
| Rework (incomplete forms returned, 30% of requests) | 0.6 days avg (288 min) | 12% |
| Transport (paper forms between buildings) | 0.5 days (240 min) | 10% |

Dominant wastes: waiting and defects. Countermeasures: parallel e-approval with thresholds, and a mistake-proofed e-form.

<!-- ================================================== PATTERNS OF VARIATION -->
::: node multi_vari_analysis
name: Multi-Vari Analysis
type: Tool
summary: A graphical study that samples a process in a structured way (consecutive units at several times, several positions within each unit) and plots the results to show which family of variation (positional, cyclical or temporal) dominates, focusing the search for root causes before formal experiments.
aliases: Multi-vari chart, multivari, multi-variable chart
part_of: topic_variation_analysis
phase: Analyze, Measure
uses: families_of_variation
related: shainin_methods, variance_components, stratification
bok: IASSC 3.1
:::
### Procedure
1. Choose the sampling structure. For example, every 2 hours (temporal), take 5 consecutive parts (cyclical), and measure each part at 3 positions (positional).
2. Collect data over enough time to capture the typical total variation, ideally until about 80% of the historical range has been seen.
3. Plot each unit as a vertical line spanning its within-unit measurements. Group consecutive units, connect the group means, and arrange the groups in time order.
4. See which family shows the largest spread:
   - **long lines within units** → positional (within-piece, taper, out-of-round);
   - **big jumps between consecutive units** → cyclical (unit-to-unit, cavity-to-cavity);
   - **big shifts between time groups** → temporal (shift, warm-up, tool wear, lots).

The study was introduced by Leonard Seder (1950) and championed by Dorian Shainin. Quantify each family with [[variance_components]], then test the specific causes within the dominant family.

{{example:multi_vari_example}}

::: node families_of_variation
name: Families of Variation (Positional, Cyclical, Temporal)
type: Concept
summary: The three broad families of variation sources used in multi-vari studies: positional (within a unit or between locations, cavities, machines), cyclical (between consecutive units, batches or lots) and temporal (over time: hour, shift, day, season).
aliases: Positional variation, cyclical variation, temporal variation, sources of variation
part_of: topic_variation_analysis
related: multi_vari_analysis, shainin_methods, rational_subgrouping
:::
| Family | Examples of variation | Typical root causes |
|---|---|---|
| **Positional** | Within a part (taper, flatness), across a sheet, cavity-to-cavity, machine-to-machine, spindle-to-spindle | Fixture, tool geometry, temperature gradient, mold design |
| **Cyclical** | Consecutive parts, batch-to-batch, lot-to-lot, load-to-load | Material lot, cycle-to-cycle setting variation, operator handling |
| **Temporal** | Hour-to-hour, shift-to-shift, day-to-day, week-to-week | Tool wear, warm-up, ambient temperature, shift practices, maintenance |

**Use:** identify the dominant family before chasing individual Xs. If the variation is mostly temporal, there is no point in redesigning the fixture.

::: node variance_components
name: Variance Components Analysis
type: Tool
summary: Estimating how much of the total variance comes from each hierarchical source (for example lot, batch within lot, unit within batch, measurement) using random-effects or nested ANOVA. Effort can then be focused where most of the variance lives.
aliases: Components of variance, nested ANOVA, random effects ANOVA, VCA
part_of: topic_variation_analysis
phase: Analyze
uses: variance, one_way_anova
related: gage_rr, multi_vari_analysis, gage_rr_nested
:::
```formula
σ²_total = σ²_lot + σ²_batch(lot) + σ²_unit(batch) + σ²_measurement
(estimated from the expected mean squares of a nested random-effects ANOVA)
```
### Example: coating weight (illustrative results)
| Source | Variance | % of total |
|---|---|---|
| Supplier lot | 5.5 | 55% |
| Batch within lot | 2.5 | 25% |
| Panel within batch | 1.5 | 15% |
| Measurement | 0.5 | 5% |
| **Total** | **10.0** | 100% |

**Conclusion:** working on panel-to-panel uniformity can remove at most 15% of the variance. Lot-to-lot variation from the supplier is the big lever, so pursue supplier capability and incoming specifications.

[[gage_rr|Gage R&R]] is a special case: total = part + operator + interaction + repeatability.
