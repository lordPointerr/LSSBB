<!-- domain: dfss -->
# Design for Six Sigma (DFSS)

<!-- ========================================================= ROADMAPS -->
::: node dfss_vs_dmaic
name: DFSS vs DMAIC
type: Concept
summary: DMAIC improves an existing process by finding and fixing root causes of variation. DFSS creates a new product or process (or redesigns one that has hit its entitlement), so that it meets customer requirements with Six Sigma capability from launch.
aliases: DFSS versus DMAIC, when to use DFSS
part_of: topic_dfss_methodologies
contrasts_with: dmaic
related: dmadv, choosing_a_methodology
bok: ASQ CSSBB IX.A
:::
| | DMAIC | DFSS (e.g. DMADV) |
|---|---|---|
| Starting point | Existing process with a performance gap | New product or process, or a redesign |
| Focus | Root causes of defects and variation | Customer requirements → robust design |
| Key tools | MSA, capability, hypothesis tests, regression, DOE, SPC | VOC, QFD, Kano, TRIZ, Pugh, DOE/RSM, robust design, tolerance design, Monte Carlo, reliability |
| Main output | Improved, controlled process | New design with predicted capability |
| Typical duration | 3–6 months | 6–18+ months |
| Measure of success | Reduced DPMO / COPQ, sustained gain | Launch meeting CTQs at the target sigma level, low warranty |

**When to switch from DMAIC to DFSS:** the analysis shows that the process cannot reach the goal however well it is run (its entitlement is too low), so the design itself must change.

::: node dmadv
name: DMADV
type: Methodology
summary: The most common DFSS roadmap: Define the design goals, Measure the customer needs and CTQs, Analyze and select a design concept, Design the details and optimize them, and Verify the design's performance with pilots before full launch.
aliases: DMADV, Define-Measure-Analyze-Design-Verify
part_of: topic_dfss_methodologies
is_a: dfss
uses: qfd, kano_model, pugh_matrix, triz, design_of_experiments, tolerance_design, pilot_study
contrasts_with: dmaic
bok: ASQ CSSBB IX.A
:::
| Phase | Purpose | Typical deliverables and tools |
|---|---|---|
| **Define** | Project goals, scope, business case, design charter | Charter, multi-generation plan, risk assessment |
| **Measure** | Identify customers, capture VOC, translate it to CTQs with targets | VOC, [[kano_model|Kano]], [[qfd|QFD]] HOQ 1, [[benchmarking]], CTQ scorecard |
| **Analyze** | Generate and evaluate concepts, select the best; high-level design | [[functional_requirements|Functional analysis]], [[triz|TRIZ]], [[pugh_matrix|Pugh]], [[dfmea|DFMEA]], capability predictions |
| **Design** | Detailed design; optimize parameters and tolerances; plan the process | [[design_of_experiments|DOE]]/[[response_surface_methodology|RSM]], [[robust_design]], [[tolerance_design]], [[monte_carlo_simulation|Monte Carlo]], [[dfx|DFX]], [[design_scorecard]] |
| **Verify** | Pilot, validate against the CTQs, hand over to production / operations | [[pilot_study|Pilot]], capability study, [[control_plan]], [[design_review|design reviews]] |

**Example (service design):** designing a new online mortgage pre-approval process. CTQs: decision within 10 minutes, 99.5% data accuracy, an effortless experience (CES ≤ 2). Concepts are compared with Pugh, the chosen design is simulated ([[discrete_event_simulation]]), then piloted with 200 applicants and verified against the CTQs before national rollout.

::: node dmadov
name: DMADOV
type: Methodology
summary: A DFSS roadmap that adds an explicit Optimize phase to DMADV: Define, Measure, Analyze, Design, Optimize, Verify. It emphasizes robust parameter and tolerance optimization before verification.
aliases: DMADOV
part_of: topic_dfss_methodologies
is_a: dfss
extends: dmadv
uses: robust_design, response_optimization, tolerance_design
bok: ASQ CSSBB IX.A
:::
The Optimize phase uses [[response_surface_methodology|RSM]], [[parameter_design|parameter design]], [[response_optimization|multi-response optimization]], [[tolerance_design]] and [[statistical_tolerancing]] to make the design robust and producible at the target capability, before the Verify pilot.

::: node idov
name: IDOV
type: Methodology
summary: A four-phase DFSS roadmap, Identify, Design, Optimize, Validate (or Verify), popular in product engineering. Related variants include CDOV (Concept, Design, Optimize, Verify).
aliases: IDOV, CDOV, Identify Design Optimize Validate
part_of: topic_dfss_methodologies
is_a: dfss
related: dmadv
:::
| Phase | Content |
|---|---|
| **Identify** | VOC, CTQs, QFD, competitive benchmarking, business case |
| **Design** | Functional requirements, concepts, selection (Pugh), DFMEA, transfer functions |
| **Optimize** | DOE and RSM to build transfer functions, robust design, tolerance allocation, capability prediction |
| **Validate** | Prototype testing, reliability testing, pilot production, capability confirmation |

::: node dcov
name: DCOV
type: Methodology
summary: Ford Motor Company's DFSS roadmap: Define, Characterize, Optimize, Verify. It emphasizes transfer functions linking customer-level requirements to system and component design parameters, and the management of noise factors.
aliases: DCOV, Ford DFSS
part_of: topic_dfss_methodologies
is_a: dfss
related: noise_factors, noise_strategies, p_diagram
:::
| Phase | Content |
|---|---|
| **Define** | Customer-driven requirements, the project's "Y", the target |
| **Characterize** | System decomposition, transfer functions (Y = f(x)), P-diagrams, noise factors |
| **Optimize** | Robust design (parameter design), tolerance design, minimizing sensitivity to noise |
| **Verify** | Confirm the capability and reliability of the design against the requirements |

Ford's DFSS teaching popularized the classification of [[noise_factors|five noise factors]] and the [[noise_strategies|noise strategies]].

::: node dmedi
name: DMEDI
type: Methodology
summary: A design roadmap (Define, Measure, Explore, Develop, Implement) used by some organizations and consultancies to design or redesign processes. It combines VOC, concept exploration, Lean design and implementation.
aliases: DMEDI
part_of: topic_dfss_methodologies
is_a: dfss
related: dmadv
:::
**Explore** (generate and evaluate concepts, often with Lean principles and simulation) and **Develop** (detailed design and pilot) replace DMADV's Analyze and Design. **Implement** includes the full rollout and controls. It is used particularly for service and transactional process redesign.

<!-- ================================================================= DFX -->
::: node dfx
name: Design for X (DFX)
type: Concept
summary: A family of design guidelines and analyses that optimize a design for a specific life-cycle concern X, such as manufacturability, assembly, reliability, maintainability, testability, cost or environment, by bringing downstream knowledge into the design phase.
aliases: DfX, design for excellence
part_of: topic_dfx
related: dfss, design_review
bok: ASQ CSSBB IX.B
:::
**Why it matters:** decisions made early in design commit most of a product's life-cycle cost. Changes get dramatically more expensive the later they occur (concept → design → tooling → production → field).

**How DFX is applied:** cross-functional design teams (concurrent engineering), checklists and design rules, quantitative indices (for example the DFA efficiency), and DFX reviews at design gates.

| X | Node |
|---|---|
| Manufacturability | [[dfm|DFM]] |
| Assembly | [[dfa|DFA]] / [[dfma|DFMA]] |
| Reliability | [[design_for_reliability]] |
| Maintainability / serviceability | [[design_for_maintainability]] |
| Testability | [[design_for_testability]] |
| Cost | [[design_for_cost]] |
| Environment | [[design_for_environment]] |

::: node dfm
name: Design for Manufacturability (DFM)
type: Tool
summary: Designing parts so they can be produced easily, consistently and economically with available processes: robust tolerances matched to process capability, standard materials and features, process-appropriate geometry, and fewer operations and setups.
aliases: DFM, design for manufacturing, producibility
part_of: topic_dfx
is_a: dfx
related: dfa, process_capability, tolerance_design
phase: Improve
:::
### Guidelines
- Specify tolerances **no tighter than function requires**, and check them against the process Cpk.
- Use **standard materials, sizes, holes and fasteners**. Avoid special tooling.
- Follow **process-specific rules:** uniform wall thickness and draft angles (molding), minimum bend radii (sheet metal), avoiding deep narrow pockets (machining), designing for one-direction machining (fewer setups).
- Minimize the number of operations and setups, and make datums clear for fixturing.
- Involve manufacturing engineers and suppliers early.

**Example:** changing a hole tolerance from ±0.01 mm to ±0.05 mm (function allows it) lets a drilled hole replace a reamed one, saving an operation, with Cpk going from 0.8 to 2.1.

::: node dfa
name: Design for Assembly (DFA)
type: Tool
summary: Design guidelines and analysis (notably Boothroyd-Dewhurst DFA) aimed at reducing assembly time and errors: minimize the part count, eliminate separate fasteners, design parts for easy handling and insertion (symmetric or clearly asymmetric, self-locating), and build from the top down.
aliases: DFA, Boothroyd Dewhurst DFA, assembly efficiency
part_of: topic_dfx
is_a: dfx
developed_by: person_boothroyd_dewhurst
related: dfma, poka_yoke
phase: Improve
:::
### Minimum part count test (for each part, ask)
1. Does the part move relative to the parts already assembled?
2. Must it be of a different material, or isolated, from the other parts?
3. Must it be separate to allow assembly or disassembly of other parts?

If all three answers are "no", the part is a candidate for **elimination or integration** into another part.

### DFA efficiency index (Boothroyd-Dewhurst)
```formula
E_DFA = (3 s × N_min) / t_total
```
3 s is an ideal assembly time per part.

**Example:** N_min = 4 theoretically necessary parts and a total assembly time of 120 s give E = 12/120 = **10%**. A redesign with snap fits and integrated features reaches 45 s, so E = 27%.

**Mistake-proofing link:** parts that can only fit one way ([[poka_yoke]]) prevent assembly errors.

::: node dfma
name: Design for Manufacture and Assembly (DFMA)
type: Methodology
summary: The combined application of DFA (simplify the product structure, reduce parts) and DFM (estimate and reduce the cost of making each part), popularized by Boothroyd and Dewhurst, to minimize total product cost early in design.
aliases: DFMA, DFM/DFA
part_of: topic_dfx
is_a: dfx
uses: dfa, dfm
developed_by: person_boothroyd_dewhurst
:::
**Typical sequence:** DFA analysis to simplify the structure first (the biggest savings: fewer parts mean fewer suppliers, inventory, assembly steps and failure points) → DFM cost estimation of the remaining parts → material and process selection → iterate.

Published DFMA case studies commonly report large reductions in part count and assembly time. Treat any single percentage as case-specific.

::: node design_for_reliability
name: Design for Reliability (DfR)
type: Methodology
summary: Building reliability into a design through reliability requirements and allocation, derating, redundancy, physics-of-failure analysis, DFMEA and FTA, robust design, and reliability testing (ALT, HALT) and growth, instead of discovering reliability problems in the field.
aliases: DfR, reliability by design, design for reliability
part_of: topic_dfx
is_a: dfx
uses: dfmea, fault_tree_analysis, accelerated_life_testing, weibull_analysis
related: reliability, robust_design
:::
### Key practices
- Quantitative **reliability targets** (for example B10 life ≥ 100,000 km), allocated to subsystems.
- **Derating:** operate components well below their rated stress (for example capacitors at ≤ 50% of rated voltage).
- **Redundancy** for critical functions ([[reliability_block_diagram]]).
- **Physics of failure:** understand the mechanisms (fatigue, corrosion, electromigration) and design margins against them.
- DFMEA / FTA to find weak points. Design reviews focused on reliability.
- **Testing:** ALT for life prediction, HALT to find weaknesses fast, reliability growth (test-analyze-fix).
- Field data feedback (warranty Weibull analysis).

::: node design_for_maintainability
name: Design for Maintainability / Serviceability
type: Tool
summary: Designing products so they can be inspected, maintained and repaired quickly and correctly: modular line-replaceable units, accessibility, standard tools and fasteners, built-in diagnostics and mistake-proofed service, to minimize MTTR and life-cycle cost.
aliases: Design for serviceability, DfS, maintainability
part_of: topic_dfx
is_a: dfx
related: mttr, availability, planned_maintenance
phase: Improve
:::
**Guidelines:** modular design (swap a unit, repair it off-line) · access without removing other parts · few, standard tools · captive fasteners · diagnostics and fault codes · clear labelling · mistake-proofed connectors · consumables replaceable by users.

**Metric:** the target MTTR ([[mttr]]) and the resulting [[availability]] = MTBF / (MTBF + MTTR).

::: node design_for_testability
name: Design for Testability (DfT)
type: Tool
summary: Designing products (especially electronics and software) so that faults can be detected and isolated easily and economically, through test access points, built-in self-test, boundary scan and observable and controllable states.
aliases: DfT, testability, built-in self-test, BIST, boundary scan
part_of: topic_dfx
is_a: dfx
related: detection_rating, design_for_maintainability
phase: Improve
:::
**Electronics:** test points for in-circuit test, boundary scan (JTAG, IEEE 1149.1), built-in self-test (BIST), and partitioning to isolate faults.

**Software:** modular design, dependency injection, logging and observability, automated tests.

**Link to FMEA:** better testability improves **detection** ratings and shortens diagnosis in service.

::: node design_for_cost
name: Design for Cost (Target Costing, Value Engineering)
type: Tool
summary: Designing to meet an allowable cost derived from the market price (target costing: price − target margin = allowable cost), using value engineering and value analysis to deliver the required functions at the lowest life-cycle cost.
aliases: DfC, target costing, value engineering, value analysis, life-cycle cost
part_of: topic_dfx
is_a: dfx
related: qfd, dfma, cost_benefit_analysis
phase: Improve
:::
```formula
Allowable (target) cost = Target selling price − Target profit margin
Value = Function / Cost
```
- **Value analysis / engineering** was developed by Lawrence Miles at General Electric in the late 1940s. It asks: What does it do (function)? What does it cost? What else could do the job? What would that cost?
- **Life-cycle cost:** acquisition + operation + maintenance + disposal. A cheaper part with lower reliability can raise the total cost.

::: node design_for_environment
name: Design for Environment (DfE)
type: Tool
summary: Designing products and processes to minimize environmental impact across the life cycle (materials, energy, emissions, use, end of life), using life-cycle assessment, material restrictions (such as RoHS and REACH), design for disassembly and recycling, and circular-economy principles.
aliases: DfE, ecodesign, sustainable design, design for sustainability, LCA
part_of: topic_dfx
is_a: dfx
related: pestle_analysis
phase: Improve
:::
**Practices:** life-cycle assessment (ISO 14040/14044) to find the impact hotspots; low-impact and recycled materials; energy efficiency in use; fewer material types; design for disassembly (snap fits, labelled plastics); take-back programmes; compliance with substance regulations (EU RoHS, REACH).

**Lean link:** waste reduction (material, energy, scrap) is both a Lean and an environmental goal ("green Lean").

<!-- ======================================================= ROBUST DESIGN -->
::: node robust_design
name: Robust Design
type: Methodology
summary: Designing products and processes whose performance stays on target despite noise (manufacturing variation, environmental conditions, customer usage, ageing) by choosing control-factor settings that minimize sensitivity to noise, rather than trying to eliminate the noise itself.
aliases: Robust engineering, Taguchi methods, robustness, insensitivity to noise
part_of: topic_robust_design
developed_by: person_taguchi
uses: p_diagram, noise_factors, parameter_design, signal_to_noise_ratio, taguchi_orthogonal_arrays
related: taguchi_loss_function, tolerance_design, design_of_experiments
bok: ASQ CSSBB IX.C
:::
### Taguchi's three stages of design
1. **System design:** choose the technology and concept.
2. **[[parameter_design|Parameter design]]:** choose control-factor nominal values that make performance insensitive to noise. This is the cheapest stage, because it uses non-linearities and control × noise interactions.
3. **[[tolerance_design|Tolerance design]]:** tighten tolerances (at a cost) only where needed.

### Classic illustration: Ina Tile (Japan, 1950s)
A kiln's uneven temperature caused tile dimension variation. Rebuilding the kiln (removing the noise) was expensive. Experiments found that **increasing the lime content** of the clay mix made the tile dimensions far less sensitive to the kiln temperature. The noise remained, but its effect was neutralized at low cost. This story is often used to introduce Taguchi's robust design.

### How robustness shows up in data
A **control × noise interaction:** at one setting of the control factor, the response changes a lot when the noise changes; at another setting, it barely changes. Choose the flat setting, then adjust the mean to target with a factor that affects the mean but not the variation.

::: node p_diagram
name: P-Diagram (Parameter Diagram)
type: Tool
summary: A block diagram of a system's ideal function showing the input signal, the intended output (response), the control factors (designer's choices), the noise factors (uncontrollable variation) and the error states (unintended outputs or failure modes). It is used in robust design and DFMEA.
aliases: Parameter diagram, P diagram
part_of: topic_robust_design
phase: Analyze, Improve
uses: noise_factors
feeds: dfmea
related: robust_design, functional_requirements
:::
### Example: automotive brake system
| Element | Content |
|---|---|
| **Signal** | Pedal force |
| **Ideal response** | Vehicle deceleration proportional to pedal force |
| **Control factors** | Pad material, rotor diameter and thickness, caliper piston area, cooling vents |
| **Noise factors** | Temperature (fade), water and humidity, pad and rotor wear, load, road salt corrosion, manufacturing variation in friction coefficient |
| **Error states** | Fade, judder, squeal, pull to one side, excessive pedal travel |

The error states become **failure modes** and the noise factors become **causes** in the [[dfmea|DFMEA]]. The control factors are candidates for a robust-design DOE.

::: node noise_factors
name: Noise Factors
type: Concept
summary: Sources of variation that are impossible, too costly or undesirable to control in normal use: unit-to-unit (manufacturing) variation, deterioration over time, customer usage, external environment and interactions with neighbouring systems. Robust design makes performance insensitive to them.
aliases: Noise, outer noise, inner noise, unit-to-unit variation, five noise factors
part_of: topic_robust_design
related: p_diagram, noise_strategies, robust_design, doe_terminology
bok: ASQ CSSBB IX.C
:::
| Category (Ford DFSS's five noise factors) | Taguchi term | Examples |
|---|---|---|
| Piece-to-piece variation | Inner noise (unit-to-unit) | Dimensional variation, material properties |
| Changes over time / usage | Inner noise (deterioration) | Wear, fatigue, drift, ageing |
| Customer usage / duty cycle | Outer noise | Heavy loads, aggressive driving, misuse |
| External environment | Outer noise | Temperature, humidity, dust, vibration |
| System interactions | Outer noise | Heat from neighbouring components, electrical noise |

**In experiments:** noise factors can be deliberately varied (an outer array, or a compounded noise factor with "worst-case low" and "worst-case high" combinations) to find robust settings.

::: node noise_strategies
name: Noise Strategies (Counter-Measures to Noise)
type: Concept
summary: Options for dealing with noise in a design: change the technology, make the design robust (parameter design), reduce or remove the noise (tighter control), compensate (feedback or feedforward), disguise or divert the noise (shielding), or detect and fail safe. Robustness is usually the most economical.
aliases: Noise strategy, robustness strategies, noise countermeasures
part_of: topic_robust_design
related: noise_factors, robust_design, poka_yoke
:::
| Strategy | Example (car door seal water leaks) | Cost |
|---|---|---|
| Change the technology / concept | Different door architecture | High |
| **Make the design robust** | Seal geometry with a wide sealing band, tolerant of gap variation | Low to medium (best) |
| Reduce or remove the noise | Tighter door-gap tolerance in assembly | Medium to high |
| Compensate | Adjustable hinges set at assembly (feedforward) | Medium |
| Disguise / divert | Drain channels that route the water away | Low |
| Accept / detect and react | Water test on 100% of cars and rework | Ongoing cost (appraisal) |

::: node parameter_design
name: Parameter Design (Robust Parameter Design)
type: Methodology
summary: Taguchi's second design stage: choose the nominal levels of control factors to minimize the response's sensitivity to noise (often using crossed arrays or control × noise interaction models), then use an adjustment factor to bring the mean to target. This is known as two-step optimization.
aliases: Robust parameter design, RPD, two-step optimization
part_of: topic_robust_design
is_a: robust_design
uses: taguchi_orthogonal_arrays, signal_to_noise_ratio, design_of_experiments
related: response_optimization
:::
### Two-step optimization
1. **Reduce the variability:** choose the settings of the factors that affect variation (maximize S/N, or minimize the modelled variance from control × noise interactions).
2. **Adjust to target:** use a factor that shifts the mean without affecting the variation (an "adjustment" or scaling factor).

### Modern (response-model) approach
Run a combined array including both control and noise factors and fit y = f(control, noise, control × noise). Then derive the mean and variance models (the variance transmitted from the noise through the interactions) and optimize both. This is more efficient and more informative than crossed arrays with S/N ratios.

::: node taguchi_loss_function
name: Taguchi Loss Function
type: Concept
summary: Taguchi's quadratic model of the economic loss to society caused by deviation from target, L(y) = k(y − T)². Any deviation, even within specifications, causes loss, so quality means minimizing variation around the target, not just conforming to specifications ("goalpost" thinking).
aliases: Quadratic loss function, quality loss function, loss to society
part_of: topic_robust_design
developed_by: person_taguchi
related: cpm, quality_definition, case_sony_color_density, tolerance_design, signal_to_noise_ratio
bok: ASQ CSSBB IX.C
:::
```formula
Nominal-the-best:  L(y) = k (y − T)²,   k = A / Δ²   (A = loss at the functional limit T ± Δ)
Expected loss per unit:  E[L] = k [ σ² + (μ − T)² ]
Smaller-the-better: L = k y²        Larger-the-better: L = k / y²
```
### Goalpost vs loss-function thinking
- **Goalpost view:** every part inside the specification is equally good, and loss jumps from 0 to the full scrap cost at the limit.
- **Loss-function view:** loss grows continuously with the distance from target. A part just inside the limit is nearly as bad as one just outside.

**Consequences:** reducing variation around the target pays even when everything is already in specification. Cpm captures this ([[cpm]]). The [[case_sony_color_density|Sony colour-density case]] is the classic real-world illustration.

{{example:taguchi_loss_example}}

::: node signal_to_noise_ratio
name: Signal-to-Noise (S/N) Ratio
type: Metric
summary: Taguchi's performance statistics, measured in decibels, that combine the mean and the variability of a response into a single robustness measure to be maximized. There are nominal-the-best, smaller-the-better and larger-the-better forms, plus dynamic S/N ratios.
aliases: S/N ratio, SN ratio, signal to noise
part_of: topic_robust_design
developed_by: person_taguchi
related: parameter_design, taguchi_orthogonal_arrays, taguchi_loss_function
phase: Improve
:::
```formula
Nominal-the-best (type I):   S/N = 10 log₁₀( ȳ² / s² )
Smaller-the-better:          S/N = −10 log₁₀( (1/n) Σ yᵢ² )
Larger-the-better:           S/N = −10 log₁₀( (1/n) Σ 1/yᵢ² )
```
In every case, **larger S/N means better** (more robust). Compute S/N for each inner-array run across the outer-array noise conditions, then analyze S/N as the response.

**Critique:** the S/N ratio can confound location and dispersion effects, and depends on the model assumptions. Many statisticians recommend analyzing the mean and log(s) separately. The *purpose*, finding settings that minimize variation, is sound.

<!-- ======================================================= TOLERANCE DESIGN -->
::: node tolerance_design
name: Tolerance Design
type: Methodology
summary: Setting and allocating tolerances economically, as tight as function requires and no tighter, considering process capability, the cost of tighter tolerances and the loss to the customer. It includes Taguchi's economic tolerance formula and statistical tolerancing.
aliases: Tolerance allocation, economic tolerancing, setting tolerances
part_of: topic_tolerance_design
phase: Improve
uses: tolerance_stackup, statistical_tolerancing, taguchi_loss_function, process_capability
related: specification_limits, robust_design, dfm
bok: ASQ CSSBB IX.C
:::
### Taguchi's economic tolerance
```formula
Δ = √(A / A₀) × Δ₀
Δ₀ = functional (customer) limit,  A₀ = loss when the product fails at Δ₀ in the customer's hands
A  = cost of correcting the item in the factory (adjust, rework, scrap)
```
**Example:** a power-supply output voltage causes customer failure at ±10 V from target (Δ₀), with a loss A₀ = $100 (repair, goodwill). Adjusting a unit in the factory costs A = $1. Then Δ = √(1/100) × 10 = **±1 V**. The factory should adjust any unit more than 1 V off target, because doing so costs less than the expected customer loss.

### Good practice
- Derive tolerances from **function** (and stack-up analysis), not from habit or "standard title-block tolerances".
- Check them against **process capability**. A tolerance the process cannot hold (Cpk < 1.33) needs a process or design change, not just inspection.
- Identify the few tolerances that drive the assembly variation (**sensitivity / contribution analysis**), and tighten only those.

::: node tolerance_stackup
name: Tolerance Stack-Up (Worst Case vs RSS)
type: Tool
summary: Analyzing how part tolerances combine in an assembly dimension. Worst-case analysis adds the tolerances linearly (guaranteeing fit but over-conservative); root-sum-square (RSS) and Monte Carlo methods add the variation statistically, which allows looser part tolerances for the same assembly risk.
aliases: Tolerance stack, stack-up analysis, RSS, root sum square, worst case analysis
part_of: topic_tolerance_design
phase: Improve
uses: variance, monte_carlo_simulation
related: statistical_tolerancing, tolerance_design
requires: variance, normal_distribution
:::
```formula
Worst case:   T_assy = Σ |aᵢ| Tᵢ
RSS:          T_assy = √( Σ (aᵢ Tᵢ)² )      (aᵢ = sensitivity, usually ±1 for linear stacks)
Based on:     σ²_assy = Σ aᵢ² σᵢ²   (variances of independent parts add)
```
**Example:** 4 parts in a linear stack, each ±0.10 mm.
- Worst case: ±0.40 mm.
- RSS: ±√(4 × 0.01) = **±0.20 mm**.
- If the assembly allows ±0.30 mm, worst case says the design fails, while RSS says it is fine statistically, assuming independent, centred, normally distributed parts whose tolerances represent ±3σ.

**RSS assumptions:** if the parts are not centred (the mean shifts), the real stack is worse. Hence the "inflated" RSS rules (see [[statistical_tolerancing]]) and Monte Carlo analysis with realistic distributions.

{{example:tolerance_stack_mc}}

::: node statistical_tolerancing
name: Statistical Tolerancing
type: Concept
summary: Assigning and evaluating tolerances based on the statistical distributions of the part characteristics (process capability) rather than worst-case extremes, typically using RSS or Monte Carlo stack-ups. It requires that the part processes be capable and centred, or that the analysis be inflated for shifts.
aliases: Statistical tolerance analysis, Bender method, inflated RSS
part_of: topic_tolerance_design
uses: process_capability, tolerance_stackup
related: cpk, sigma_shift
:::
### Conditions for safe use
- Part processes are **stable and capable** (for example Cpk ≥ 1.33), and their means are **controlled near nominal** (SPC).
- The characteristics are independent (no common machine or batch effects).
- Enough parts are combined (the CLT helps for 4+ contributors).

### Protecting against mean shifts
A historical rule of thumb multiplies the RSS result by about **1.5** (often associated with Arthur Bender's 1960s work), or adds explicit mean shifts in a Monte Carlo model. Six Sigma's [[sigma_shift|1.5σ shift]] is a related idea.

**Contract implication:** suppliers must be held to Cpk and centring requirements, not just "in tolerance", because statistical tolerances assume capability.

<!-- ======================================================== DESIGN TOOLS -->
::: node axiomatic_design
name: Axiomatic Design
type: Methodology
summary: Nam Suh's design framework, which maps functional requirements (FRs) to design parameters (DPs) and process variables (PVs) across domains, and evaluates designs with two axioms: maintain the independence of FRs (an uncoupled or decoupled design matrix), and minimize the information content.
aliases: Axiomatic design, Suh, independence axiom, information axiom, design matrix
part_of: topic_design_tools
developed_by: person_suh
uses: functional_requirements
related: qfd, triz, dfss
:::
### Domains
Customer needs (CAs) → **Functional requirements (FRs)** → **Design parameters (DPs)** → **Process variables (PVs)**, decomposed top-down by "zigzagging" between the domains.

### Axiom 1: Independence
In the design equation {FR} = [A]{DP}:
- **Uncoupled design:** diagonal matrix. Each DP affects one FR. Best.
- **Decoupled design:** triangular matrix. The DPs can be adjusted in a sequence. Acceptable.
- **Coupled design:** a full matrix. Changing one DP disturbs several FRs. Avoid.

### Classic example: water faucet
FR1 = control the flow rate, FR2 = control the temperature.
- **Two-handle faucet** (hot and cold valves): each handle affects both flow and temperature, a **coupled** design. Users must iterate.
- **Single-lever mixer:** lifting controls the flow, rotating controls the temperature, an **uncoupled** design.

### Axiom 2: Information
Among designs that satisfy Axiom 1, choose the one with the highest probability of meeting the FRs (minimum information content), which links directly to process capability.

::: node functional_requirements
name: Functional Requirements (FRs)
type: Concept
summary: The minimum set of independent, solution-neutral, measurable statements of what a design must do, derived from customer needs and CTQs. They are the bridge from VOC to design parameters in DFSS, QFD and axiomatic design.
aliases: FRs, functional requirement, function analysis, functional decomposition
part_of: topic_design_tools
related: ctq, qfd, axiomatic_design, p_diagram
:::
### Writing good FRs
- Use the form **verb + noun + measurable target**: "deliver 2–4 L/min of water at 38 ± 2 °C".
- Keep them **solution-neutral** ("transmit torque", not "use a gear").
- Keep them independent and complete, without redundancy.

**Function analysis tools:** a FAST diagram (Function Analysis System Technique: "how?" to the right, "why?" to the left), function trees, and [[p_diagram|P-diagrams]] for each function.

::: node design_review
name: Design Review
type: Concept
summary: A formal, documented, systematic evaluation of a design by competent people independent of the designer, held at defined stages (concept, preliminary, critical, production-readiness) to check requirements, risks, manufacturability and verification, and to decide whether to proceed.
aliases: Design reviews, gate review, PDR, CDR, production readiness review
part_of: topic_design_tools
related: dfmea, dfx, tollgate_review, design_scorecard
:::
### Typical stages
| Review | Focus |
|---|---|
| Concept review | Requirements captured? Concepts evaluated? Risks? |
| Preliminary design review (PDR) | Architecture, FRs → DPs, DFMEA, preliminary capability |
| Critical design review (CDR) | Detailed design, tolerances, DFX, verification plan, predicted capability (scorecard) |
| Production readiness review | PFMEA, control plan, capability studies, MSA, supplier readiness, PPAP |

**Good practices:** independent reviewers (not just the design team), checklists, data rather than slides, action items tracked to closure. ISO 9001 requires design and development reviews at suitable stages (clause 8.3).

::: node design_scorecard
name: DFSS Design Scorecard
type: Tool
summary: A DFSS tracking tool that records each CTQ and its contributing parts and processes with its predicted capability (mean, σ, Z or DPMO), and rolls up to a predicted product-level quality (for example total DPU or RTY), updated as the design matures.
aliases: Design scorecard, DFSS scorecard, capability scorecard
part_of: topic_design_tools
uses: process_capability, dpmo, monte_carlo_simulation
related: design_review, dmadv
phase: Improve
:::
### Typical scorecards
| Scorecard | Content |
|---|---|
| **Performance** | Each CTQ: target, specification, predicted μ and σ (from transfer functions or Monte Carlo), Z / DPMO |
| **Parts** | Each critical part characteristic: supplier capability data |
| **Process** | Each assembly or process step: predicted DPU (from historical opportunity data) |
| **Software** | Defect density predictions |

**Roll-up:** total predicted DPU = Σ DPU, and predicted RTY ≈ e^(−DPU). It shows at each design review whether the design is on track for the target sigma level, and which elements drive the predicted defects.

<!-- ========================================================== RELIABILITY -->
::: node reliability
name: Reliability
type: Concept
summary: The probability that an item performs its intended function without failure for a specified time under stated conditions, R(t) = P(T > t). It is quality over time, and is quantified with failure rates, MTBF, life distributions and B-lives.
aliases: Reliability function, R(t), survival function, reliability engineering
part_of: topic_reliability
uses: weibull_distribution, exponential_distribution
related: bathtub_curve, failure_rate, mtbf, design_for_reliability, availability
bok: ASQ CSSBB IX.B
:::
```formula
R(t) = 1 − F(t)          f(t) = dF/dt          h(t) = f(t) / R(t)   (hazard / failure rate)
B10 life: time by which 10% of units fail,  F(B10) = 0.10
```
**Definition elements:** the *probability* · the *intended function* (and what counts as failure) · the *time or cycles* · the *conditions* (temperature, load, environment).

**Reliability vs quality:** a product can be perfect at time zero (high quality, conforming) and still fail early in use (low reliability), for example from latent defects or insufficient design margins.

::: node bathtub_curve
name: Bathtub Curve
type: Concept
summary: The typical shape of the failure rate over a product population's life: a decreasing rate during infant mortality (early failures), a roughly constant rate during the useful life (random failures), and an increasing rate during wear-out.
aliases: Bathtub curve, hazard curve, life cycle failure pattern
part_of: topic_reliability
uses: weibull_distribution
related: failure_rate, burn_in, planned_maintenance
:::
| Region | Hazard | Weibull β | Typical causes | Countermeasures |
|---|---|---|---|---|
| Infant mortality | Decreasing | < 1 | Manufacturing defects, weak components, assembly errors | Process control, burn-in or screening (ESS), better supplier quality |
| Useful life | ≈ constant | ≈ 1 | Random overstress events | Design margins (derating), redundancy |
| Wear-out | Increasing | > 1 | Fatigue, corrosion, wear | Preventive replacement before wear-out, design for longer life |

Many real products, especially electronics and software, do not show all three regions clearly. Analyze field data with [[weibull_analysis]] rather than assuming the shape.

{{example:bathtub_figure}}

::: node burn_in
name: Burn-In & Environmental Stress Screening
type: Term
summary: Operating or stressing units (temperature cycling, vibration, elevated voltage) before shipment to precipitate infant-mortality failures in the factory instead of in the field.
aliases: Burn-in, ESS, environmental stress screening, HASS
part_of: topic_reliability
related: bathtub_curve, accelerated_life_testing
:::
Burn-in is effective when early failures follow a decreasing hazard (Weibull β < 1). It costs time, equipment and some consumed life, and it hides process problems that should be fixed at the source. Use it as a temporary measure while improving process quality, and tune its duration with Weibull analysis of the screening failures.

::: node failure_rate
name: Failure Rate (Hazard Rate)
type: Metric
summary: The instantaneous rate of failure of surviving units at time t, h(t) = f(t)/R(t), often expressed as failures per hour, FIT (failures per 10⁹ device-hours) or annualized failure rate (AFR). It is constant for exponentially distributed lifetimes.
aliases: Hazard rate, lambda, FIT, AFR, failures per million hours
part_of: topic_reliability
related: mtbf, exponential_distribution, bathtub_curve, weibull_distribution
phase: Measure, Improve
:::
```formula
Constant rate (exponential):  λ = number of failures / total operating time,   R(t) = e^(−λt)
1 FIT = 1 failure per 10⁹ device-hours        AFR ≈ 1 − e^(−λ × 8760)
```
**Example:** 4 failures in 100,000 unit-hours gives λ = 4 × 10⁻⁵ per hour (40,000 FIT). AFR ≈ 1 − e^(−0.35) ≈ 30% for units running 24/7. That is high, so check whether the failures are random or early-life.

::: node mtbf
name: MTBF / MTTF
type: Metric
summary: Mean time between failures (MTBF, for repairable systems) or mean time to failure (MTTF, for non-repairable items): the average operating time between or before failures. For a constant failure rate MTBF = 1/λ, but it is not the "expected life" of an individual unit.
aliases: MTBF, MTTF, mean time between failures, mean time to failure
part_of: topic_reliability
related: failure_rate, mttr, availability, exponential_distribution
phase: Measure, Improve
:::
```formula
MTBF = Total operating time / Number of failures        (constant λ:  MTBF = 1/λ)
```
**Example:** 50 units run 2,000 h each (100,000 h) with 4 failures, so MTBF = **25,000 h**. For a 1,000-hour mission, R = e^(−1000/25000) = **0.961**.

**Common misconception:** MTBF = 25,000 h does **not** mean units last about 25,000 h. With a constant failure rate, only e⁻¹ ≈ 37% survive to the MTBF, and wear-out may occur much earlier or later. Use the B10 life or the full reliability function for life claims.

::: node mttr
name: MTTR (Mean Time to Repair)
type: Metric
summary: The average time needed to restore a failed item to operation, including detection, diagnosis, repair or replacement, and verification. It is the key maintainability metric, which together with MTBF determines availability.
aliases: MTTR, mean time to repair, mean time to restore
part_of: topic_reliability
related: availability, mtbf, design_for_maintainability, smed
phase: Measure, Improve
:::
**Reducing MTTR:** fault diagnostics and alarms; modular replacement; spare parts at point of use; standard repair procedures (standard work); trained maintainers; and SMED-like separation of preparation (external) from repair work done while the equipment is stopped (internal).

::: node availability
name: Availability
type: Metric
summary: The proportion of time a system is in a functioning condition. Inherent availability A = MTBF ÷ (MTBF + MTTR); operational availability also includes logistics and administrative delays.
aliases: Inherent availability, operational availability, uptime
part_of: topic_reliability
uses: mtbf, mttr
related: oee
phase: Measure, Improve
:::
```formula
Aᵢ (inherent) = MTBF / (MTBF + MTTR)        A₀ (operational) = MTBM / (MTBM + MDT)
```
**Example:** MTBF = 500 h and MTTR = 5 h give Aᵢ = 500/505 = **99.0%**. Halving MTTR to 2.5 h gives 99.5%. Doubling MTBF to 1,000 h gives 99.5% too. Both levers matter, so choose the cheaper one.

OEE's availability factor is related, but it also counts setups and other planned-time losses ([[oee]]).

::: node weibull_analysis
name: Weibull Analysis (Life Data Analysis)
type: Tool
summary: Fitting a Weibull distribution to failure (and suspension) times from tests or the field, usually on a Weibull probability plot or by maximum likelihood, to estimate the shape β (failure mode type) and scale η, predict B-lives and failure probabilities, and guide maintenance and warranty decisions.
aliases: Life data analysis, Weibull plot, B10 life, median ranks
part_of: topic_reliability
uses: weibull_distribution
related: reliability, bathtub_curve, accelerated_life_testing, planned_maintenance
requires: weibull_distribution, reliability
phase: Measure, Improve
:::
### Steps
1. Collect the times to failure and the **suspensions** (units still running, which are censored data). Ignoring suspensions badly biases the result.
2. Rank the data and estimate F(t) with **median ranks**, (i − 0.3)/(n + 0.4) (Bernard's approximation).
3. Plot ln(ln(1/(1 − F))) against ln(t). A straight line indicates a Weibull fit. The slope = β and the intercept gives η.
4. Or fit by **maximum likelihood** (preferred with suspensions), with confidence bounds.
5. Use the fit: B10 = η(−ln 0.9)^(1/β); P(fail by warranty end); the optimal replacement interval if β > 1.

**Interpreting β:** < 1 infant mortality → improve process and screening; ≈ 1 random → design margins; > 1 wear-out → preventive replacement and design for life.

{{example:weibull_example}}

::: node reliability_block_diagram
name: Reliability Block Diagram (RBD)
type: Tool
summary: A diagram representing how component reliabilities combine into system reliability through series (all must work), parallel (redundant) and k-out-of-n arrangements, used to calculate system reliability and identify weak links.
aliases: RBD, series parallel reliability, redundancy calculation
part_of: topic_reliability
uses: multiplication_rule
related: fault_tree_analysis, design_for_reliability
phase: Measure, Improve
:::
```formula
Series:    R_sys = R₁ × R₂ × … × Rₙ
Parallel:  R_sys = 1 − (1 − R₁)(1 − R₂)…(1 − Rₙ)
```
**Example:** a pump (R = 0.95) in series with a controller (R = 0.99) and a power supply (R = 0.98) gives R_sys = 0.95 × 0.99 × 0.98 = **0.922**. Adding a redundant parallel pump makes the pump block 1 − 0.05² = 0.9975, so R_sys = 0.9975 × 0.99 × 0.98 = **0.968**. The weakest series link, the pump, was the best place for redundancy.

::: node accelerated_life_testing
name: Accelerated Life Testing (ALT) & HALT
type: Tool
summary: Testing products at elevated stress (temperature, voltage, humidity, vibration, cycling) to produce failures quickly, then extrapolating to normal use with physics-based acceleration models (Arrhenius, inverse power law, Coffin-Manson, Peck). HALT uses step stresses to find design weaknesses rather than to predict life.
aliases: ALT, HALT, HASS, Arrhenius, acceleration factor, highly accelerated life test
part_of: topic_reliability
uses: weibull_analysis
related: design_for_reliability, burn_in
phase: Measure, Improve
:::
### Arrhenius model (temperature)
```formula
AF = exp[ (Eₐ / k) × (1/T_use − 1/T_stress) ]      k = 8.617 × 10⁻⁵ eV/K,  T in kelvin
```
**Example:** Eₐ = 0.7 eV, use 40 °C (313.15 K), test 100 °C (373.15 K). AF = exp[8,123 × (0.0031934 − 0.0026799)] = exp(4.17) ≈ **65**. 1,000 test hours ≈ 65,000 field hours, if the failure mechanism is the same at both temperatures, which must be checked.

### Other models
Inverse power law (voltage, load) · Coffin-Manson (thermal cycling fatigue) · Peck (temperature-humidity) · Eyring (multiple stresses).

### HALT / HASS
- **HALT:** step-stress to operating and destruct limits to find weak points and widen design margins. It finds weaknesses; it does not estimate life.
- **HASS:** a production screen within the margins that HALT has proven.
