<!-- domain: improve -->
# Improve Phase: solutions, designed experiments and implementation

<!-- ==================================================== SOLUTION GENERATION -->
::: node solution_generation
name: Solution Generation
type: Concept
summary: Developing many candidate solutions that address the verified root causes, by diverging first (creativity, benchmarking, proven Lean patterns, TRIZ) and converging later, and favouring solutions high on the hierarchy of effectiveness (eliminate > mistake-proof > simplify > standardize > train).
aliases: Generating solutions, idea generation, countermeasures
part_of: topic_solution_generation
phase: Improve
uses: brainstorming, brainwriting, scamper, triz, benchmarking
precedes: solution_selection
related: poka_yoke, smed, kanban
bok: ASQ CSSBB VII
:::
### Principles
- **Tie each idea to a verified root cause.** If a solution doesn't change a critical X, it won't change Y.
- **Diverge, then converge.** Quantity first, judgment later.
- **Look outside:** benchmarks in other industries, suppliers, customers, the literature, TRIZ principles.
- **Use proven patterns:** setup time → [[smed]]; overproduction and WIP → [[kanban]] / [[conwip]]; errors → [[poka_yoke]]; searching → [[five_s]]; variation in method → [[standard_work]]; unbalanced line → [[line_balancing]]; parameter drift → SPC and [[tpm]].

### Hierarchy of solution strength (strongest first)
1. **Eliminate** the step or the cause (design it out).
2. **Mistake-proof / automate:** make the error impossible or detected immediately.
3. **Simplify / combine / rearrange** (ECRS).
4. **Standardize:** standard work, checklists, visual controls.
5. **Train / inform:** necessary, but the weakest on its own.

::: node scamper
name: SCAMPER
type: Tool
summary: A creativity checklist that prompts new ideas by asking how to Substitute, Combine, Adapt, Modify (magnify or minify), Put to other uses, Eliminate, and Reverse or Rearrange elements of a product or process.
aliases: SCAMPER checklist
part_of: topic_solution_generation
phase: Improve
related: brainstorming, triz
:::
### Example: reducing invoice errors
| Prompt | Idea |
|---|---|
| **S**ubstitute | Replace manual price entry with an electronic price list lookup |
| **C**ombine | Combine order entry and invoice creation (one data entry) |
| **A**dapt | Adapt the e-commerce "cart validation" idea to order entry |
| **M**odify | Highlight mismatches between PO and invoice in red |
| **P**ut to other use | Use the customer's PO file (EDI) directly as the invoice source |
| **E**liminate | Eliminate manual re-keying of the PO number (scan the barcode) |
| **R**everse / rearrange | Validate the invoice against the PO *before* sending it, not after the customer complains |

Bob Eberle organized Alex Osborn's idea-spurring questions into the SCAMPER mnemonic in the early 1970s.

::: node triz
name: TRIZ (Theory of Inventive Problem Solving)
type: Methodology
summary: Genrich Altshuller's systematic innovation method, based on patterns found in patents. It resolves contradictions (improving one parameter worsens another) using 40 inventive principles, a contradiction matrix of 39 engineering parameters, separation principles, and the concept of the ideal final result.
aliases: TRIZ, TIPS, theory of inventive problem solving, 40 inventive principles, contradiction matrix
part_of: topic_solution_generation
phase: Improve
developed_by: person_altshuller
related: dfss, solution_generation, axiomatic_design
bok: ASQ CSSBB IX
:::
### Core concepts
- **Technical contradiction:** improving one parameter worsens another (stronger but heavier). Use the **contradiction matrix** (39 × 39 parameters) to find the inventive principles that most often resolved that pair in patents.
- **Physical contradiction:** one element must have opposite properties (hot and cold; present and absent). Resolve it by **separation** in time, in space, upon condition, or between parts and the whole.
- **Ideal final result (IFR):** the function is achieved with no cost, no harm and no added complexity, ideally "by itself".
- **Resources:** use what already exists in the system (waste heat, gravity, idle time).
- **Trends of evolution:** systems evolve predictably (for example toward more dynamism and controllability).

### A few of the 40 principles
1 Segmentation · 2 Taking out (extraction) · 10 Preliminary action · 13 The other way round · 15 Dynamics · 25 Self-service · 28 Mechanics substitution · 35 Parameter changes · 40 Composite materials.

### Example
A drinks can must be **thin** (light, cheap) yet **strong** enough to stack. The resolution comes from shape rather than more material: a domed bottom and a necked top let a thin wall carry the load (principles such as "spheroidality / curvature" and "changing the shape").

**Process example:** "We need to inspect every part (quality) but inspection takes time (productivity)." Preliminary action (10) and self-service (25) point to inspection built into the fixture, which is a poka-yoke.

<!-- ===================================================== SOLUTION SELECTION -->
::: node solution_selection
name: Solution Selection
type: Concept
summary: Choosing among candidate solutions transparently, by screening against must-have criteria, then evaluating them with weighted criteria (effectiveness on root causes, cost, time, risk, ease, sustainability), validating the favourite with data and piloting it.
aliases: Selecting solutions, solution evaluation, decision making
part_of: topic_solution_selection
phase: Improve
uses: criteria_selection_matrix, pugh_matrix, impact_effort_matrix, cost_benefit_analysis
precedes: pilot_study
bok: ASQ CSSBB VII
:::
### Typical process
1. **Screen** against "musts": legal and safe, within budget, addresses a verified root cause.
2. **Evaluate** the survivors with a [[criteria_selection_matrix]], a [[pugh_matrix]] (concepts) or an [[impact_effort_matrix]] (quick triage).
3. **Quantify** the expected benefit, ideally by prediction from a model (regression or DOE equation), and the costs ([[cost_benefit_analysis]]).
4. **Assess risk** (solution [[fmea]], [[pdpc]]).
5. **Decide with the sponsor**, then [[pilot_study|pilot]].

**Common criteria:** impact on the CTQ and root cause · cost (one-time and ongoing) · time to implement · risk and side effects · ease of sustaining · customer and employee acceptance · alignment with strategy.

::: node pugh_matrix
name: Pugh Concept Selection Matrix
type: Tool
summary: Stuart Pugh's method for comparing alternative concepts against a reference concept (the datum), criterion by criterion, as better (+), worse (−) or same (S). Totals are used to eliminate weak concepts and to combine the strengths of others into hybrids.
aliases: Pugh matrix, concept selection, datum method, Pugh analysis
part_of: topic_solution_selection
phase: Improve
is_a: prioritization_matrix
related: qfd, dfss, criteria_selection_matrix
bok: ASQ CSSBB IX
:::
### Example: new order-entry concepts vs the current process (datum)
| Criterion | Datum (current) | A: web portal | B: EDI integration | C: smart form + validation |
|---|---|---|---|---|
| Error reduction | S | + | + | + |
| Implementation cost | S | − | − | + |
| Time to implement | S | − | − | + |
| Customer effort | S | + | + | S |
| IT dependency | S | − | − | S |
| Scalability | S | + | + | S |
| **Σ+ / Σ− / ΣS** | | 3 / 3 / 0 | 3 / 3 / 0 | **3 / 0 / 3** |

C is attractive (no negatives). The team might create a **hybrid**: C now, B later for large accounts.

**Method tips:** iterate. Remove weak concepts, combine the strengths of others, and re-run against a new datum (often the leading concept). Pugh is qualitative and fast, which makes it ideal early in design ([[dfss|DFSS]]) when numbers are uncertain.

::: node criteria_selection_matrix
name: Weighted Criteria Selection Matrix
type: Tool
summary: A decision matrix in which candidate solutions are scored against weighted criteria (impact, cost, time, risk), and the weighted sums are used to rank them. It is quantitative and transparent, and builds team consensus.
aliases: Solution selection matrix, weighted decision matrix, criteria matrix
part_of: topic_solution_selection
phase: Improve
is_a: prioritization_matrix
related: pugh_matrix, project_prioritization_matrix
:::
### Example: reducing night-shift scrap (weights sum to 1.0; scores 1–5)
| Solution | Effectiveness 0.35 | Cost 0.20 | Speed 0.15 | Risk 0.15 | Sustainability 0.15 | Total |
|---|---|---|---|---|---|---|
| Poka-yoke fixture | 5 | 3 | 3 | 5 | 5 | **4.30** |
| Extra inspector | 3 | 2 | 5 | 4 | 2 | 3.10 |
| Retraining | 2 | 5 | 5 | 4 | 2 | 3.35 |
| Automated vision | 5 | 1 | 2 | 3 | 5 | 3.45 |

Check: 0.35×5 + 0.20×3 + 0.15×3 + 0.15×5 + 0.15×5 = 1.75 + 0.60 + 0.45 + 0.75 + 0.75 = 4.30.

**Sensitivity check:** if the ranking flips with small weight changes, the decision is fragile. Gather more data before deciding.

::: node impact_effort_matrix
name: Impact/Effort Matrix (PICK Chart)
type: Tool
summary: A 2×2 grid placing ideas by expected impact (benefit) and effort (cost, difficulty) to sort them into Implement (quick wins), Challenge (major projects), Possible (small improvements) and Kill (low impact, high effort).
aliases: PICK chart, impact effort grid, quick wins matrix, payoff matrix
part_of: topic_solution_selection
phase: Improve
related: criteria_selection_matrix, kaizen_event
:::
| | **Low effort** | **High effort** |
|---|---|---|
| **High impact** | **I**mplement: quick wins, do now | **C**hallenge: plan as a project; worth it but needs resources |
| **Low impact** | **P**ossible: do if convenient | **K**ill: drop |

It is fast and visual, which makes it ideal at the end of a kaizen event or brainstorming session. Validate the "impact" placements with data where possible.

<!-- ======================================================= DOE FUNDAMENTALS -->
::: node design_of_experiments
name: Design of Experiments (DOE)
type: Methodology
summary: A structured method for deliberately changing several input factors at once, according to a planned design, to determine their effects and interactions on one or more responses with minimal runs. It establishes cause and effect and finds optimal, robust settings.
aliases: DOE, designed experiments, experimental design, DoE, factorial experiments
part_of: topic_doe_fundamentals
phase: Improve, Analyze
uses: doe_terminology, randomization, replication, blocking, full_factorial_design, fractional_factorial_design
developed_by: person_fisher, person_box, person_taguchi
related: y_equals_f_x, response_surface_methodology, robust_design, ofat
bok: ASQ CSSBB VII.A · IASSC 4.3
requires: one_way_anova, randomization, replication, blocking
:::
### Why DOE beats trial and error
- **Causation:** you control the Xs, so the effects are causal (with randomization).
- **Efficiency:** every run informs every factor estimate. A 2⁴ design (16 runs) estimates 4 main effects, 6 two-factor interactions and more, with each effect estimated from all 16 runs.
- **Interactions:** only multi-factor designs reveal when the effect of one X depends on another, which [[ofat|OFAT]] misses.
- **Prediction:** it gives an equation Y = f(X) for optimizing and setting tolerances.

### Sequential experimentation (Box)
1. **Screening:** many factors (6–15), find the vital few ([[fractional_factorial_design]], [[plackett_burman_design]], [[definitive_screening_design]]).
2. **Characterization:** quantify the main effects and interactions of 2–5 factors ([[full_factorial_design]]), with centre points to check curvature.
3. **Optimization:** a curved response surface ([[response_surface_methodology]], [[central_composite_design]]).
4. **Robustness:** settings insensitive to noise ([[robust_design]], [[parameter_design]]).
5. **Confirmation** ([[confirmation_runs]]).

### Classic teaching exercises
Box's paper helicopter (maximize flight time), catapults (hit a distance target) and "statapults" teach DOE hands-on with cheap materials.

::: node doe_terminology
name: DOE Terminology
type: Concept
summary: The vocabulary of designed experiments: factors, levels, responses, runs, treatments, replication vs repetition, randomization, blocking, main effects, interactions, aliasing, resolution, orthogonality, balance, centre points, coded units, and noise and nuisance factors.
aliases: DOE vocabulary, factor, level, response, treatment, run
part_of: topic_doe_fundamentals
related: design_of_experiments, data_coding
bok: ASQ CSSBB VII.A.1 · IASSC 4.3
:::
| Term | Meaning |
|---|---|
| **Factor** | A controlled input (X): temperature, supplier, speed. Quantitative or categorical |
| **Level** | A setting of a factor: low/high (−1/+1 in coded units), or 3+ levels |
| **Response** | The measured output (Y) |
| **Treatment / run** | One combination of factor levels that is executed |
| **Design matrix** | Table of all runs with coded levels |
| **Replicate** | Independent repeat of a run, including setup (estimates pure error) |
| **Repetition** | Repeated measurement without resetting (estimates only measurement and short-term noise) |
| **Randomization** | Random run order, which protects against lurking variables |
| **Block** | A group of runs under homogeneous conditions (day, batch), used to remove nuisance variation |
| **Main effect** | Average change in Y from low to high of one factor |
| **Interaction** | When one factor's effect depends on another's level |
| **Alias / confounding** | Effects that cannot be separated in a fractional design |
| **Resolution** | Degree of aliasing (III, IV, V) |
| **Orthogonal** | Factor columns uncorrelated, so effects are estimated independently |
| **Balanced** | Each level appears equally often |
| **Centre point** | Run at the middle level of all numeric factors (checks curvature) |
| **Noise factor** | Uncontrollable variable in normal operation (humidity, wear) |
| **Nuisance factor** | Known source of variation not of interest, blocked out (batch, day) |
| **Covariate** | Measured but uncontrolled variable, included in the analysis |
| **Standard (Yates) order** | Systematic listing of runs (−,+ alternating in column A, pairs in B, …) |

::: node main_effect
name: Main Effect
type: Concept
summary: The average change in the response when a factor moves from its low to its high level, averaged over the levels of all other factors: effect = ȳ(+) − ȳ(−). The regression coefficient in coded units is half the effect.
aliases: Main effects, factor effect
part_of: topic_doe_fundamentals
related: interaction_effect, effect_estimation, main_effects_plot
:::
```formula
Effect(A) = ȳ(A+) − ȳ(A−)          Coefficient(A) = Effect(A) / 2   (coded −1/+1 units)
```
**Example:** in a 2² design with yields (A−,B−) = 60, (A+,B−) = 72, (A−,B+) = 54 and (A+,B+) = 68:
- Effect A = (72 + 68)/2 − (60 + 54)/2 = 70 − 57 = **+13**.
- Effect B = (54 + 68)/2 − (60 + 72)/2 = 61 − 66 = **−5**.

Interpret main effects with caution when large interactions exist ([[interaction_effect]]).

::: node interaction_effect
name: Interaction Effect
type: Concept
summary: An interaction exists when the effect of one factor on the response depends on the level of another factor. It appears as non-parallel lines on an interaction plot, and OFAT experimentation cannot detect it.
aliases: Interaction, two-factor interaction, 2FI, synergy, antagonism
part_of: topic_doe_fundamentals
related: main_effect, interaction_plot, two_way_anova, ofat
bok: ASQ CSSBB VII.A · IASSC 4.4
:::
```formula
Effect(AB) = ½ [ (effect of A at B+) − (effect of A at B−) ] = ȳ(AB = +) − ȳ(AB = −)
```
**Same 2² example as [[main_effect]]:** the effect of A at B− is 72 − 60 = 12, and at B+ it is 68 − 54 = 14. So AB = ½(14 − 12) = **+1**, a negligible interaction.

**Real-world interactions:** the best baking time depends on oven temperature; a drug dose's effect depends on body weight; in welding, current and travel speed interact on penetration; in a call centre, the effect of a script depends on agent tenure.

**Why it matters:** with a strong interaction, the best setting of A depends on B, so optimizing one factor at a time gives the wrong answer.

::: node randomization
name: Randomization
type: Concept
summary: Running experimental trials (or assigning treatments to units) in a random order, so that uncontrolled, lurking variables (drift, temperature, operator fatigue) are spread randomly across the treatments instead of being confounded with them. This is Fisher's key principle for valid causal inference.
aliases: Random run order, randomize
part_of: topic_doe_fundamentals
developed_by: person_fisher
related: blocking, replication, split_plot_design, case_lady_tasting_tea
bok: ASQ CSSBB VII.A.2
:::
**Example of why it matters:** a machine warms up during the day. If all "low temperature" runs are done in the morning and all "high" runs in the afternoon, the temperature effect is hopelessly confounded with warm-up. Random order breaks this link.

**Limits:** when some factors are hard to change (for example furnace temperature), complete randomization may be impractical. Use a [[split_plot_design]] and analyze it correctly, rather than secretly not randomizing.

> "Block what you can, randomize what you cannot." (an aphorism usually attributed to George Box)

::: node replication
name: Replication
type: Concept
summary: Running the same treatment combination more than once, as fully independent runs (each with its own setup), to estimate pure experimental error and increase the precision of effect estimates. It is distinct from repetition (repeated measurements of the same run).
aliases: Replicates, replicate runs, pure error
part_of: topic_doe_fundamentals
developed_by: person_fisher
contrasts_with: randomization
related: power, sample_size_determination, center_points
bok: ASQ CSSBB VII.A.2
:::
- **Replication** captures all the run-to-run variation (setup, material, environment), so it gives a valid error estimate for significance tests.
- **Repetition** (measuring the same part 3 times, or 3 consecutive parts from one setup) underestimates the error, which leads to false significance.
- **How many replicates?** Use power analysis. The standard error of an effect = 2σ/√N, where N is the total number of runs. Doubling N shrinks it by about 30%.
- Unreplicated designs rely on [[effect_principles|effect sparsity]] and [[normal_plot_of_effects|normal or Lenth plots]], or on centre points, to judge effects.

::: node blocking
name: Blocking
type: Concept
summary: Arranging experimental runs into groups (blocks) of homogeneous conditions, such as days, raw-material batches or machines, so that block-to-block nuisance variation is removed from the error, making factor effects more precise.
aliases: Blocks, block design, nuisance factor
part_of: topic_doe_fundamentals
developed_by: person_fisher
related: randomized_block_design, randomization, paired_t_test
bok: ASQ CSSBB VII.A.2
:::
**Example:** a 2³ experiment needs 8 runs, but only 4 can be done per day. Running 4 runs on day 1 and 4 on day 2, with the **block (day) confounded with the ABC interaction** (usually negligible), means a day-to-day shift does not bias any main effect or two-factor interaction.

The [[paired_t_test|paired t-test]] is the simplest form of blocking: each pair is a block.

::: node confounding_aliasing
name: Confounding & Aliasing
type: Concept
summary: In fractional factorial (and blocked) designs, certain effects cannot be estimated separately because their columns are identical. Each estimated contrast measures the sum of aliased effects, as defined by the design's generators and defining relation.
aliases: Aliasing, alias structure, confounded effects, defining relation, generator
part_of: topic_doe_fundamentals
related: fractional_factorial_design, design_resolution, blocking
bok: ASQ CSSBB VII.A.4 · IASSC 4.5
:::
**Example: 2⁴⁻¹ design** (8 runs for 4 factors) with generator **D = ABC**.
- Defining relation: **I = ABCD**.
- Multiplying each effect by I gives the aliases: A = BCD, B = ACD, C = ABD, D = ABC; **AB = CD**, **AC = BD**, **AD = BC**.
- So the "AB" column estimates AB + CD together.

**Handling aliasing**
- Choose a design of adequate [[design_resolution|resolution]].
- Use process knowledge and the [[effect_principles|heredity principle]] to decide which alias is likely to be active.
- **Fold over** (run the mirror-image fraction) or add runs to de-alias the effects that matter.

::: node design_resolution
name: Design Resolution
type: Concept
summary: A classification of fractional factorial designs by their aliasing. In Resolution III, main effects are aliased with two-factor interactions. In Resolution IV, main effects are clear of 2FIs, but 2FIs are aliased with each other. In Resolution V, main effects and 2FIs are clear of each other.
aliases: Resolution III, Resolution IV, Resolution V, design resolution
part_of: topic_doe_fundamentals
related: confounding_aliasing, fractional_factorial_design, plackett_burman_design
bok: ASQ CSSBB VII.A.4 · IASSC 4.5
:::
| Resolution | Aliasing | Typical use | Examples |
|---|---|---|---|
| **III** | Main effects ↔ 2FIs | Screening when interactions are assumed small | 2³⁻¹ (4 runs), 2⁷⁻⁴ (8 runs), Plackett-Burman |
| **IV** | Main effects clear of 2FIs; 2FIs ↔ 2FIs | Screening with some interaction protection | 2⁴⁻¹ (8), 2⁶⁻² (16), 2⁸⁻⁴ (16) |
| **V** | Main effects and 2FIs clear; 2FIs ↔ 3FIs | Characterization | 2⁵⁻¹ (16), 2⁸⁻² (64) |
| Full factorial | No aliasing | Characterization / small k | 2³ (8), 2⁴ (16) |

**Rule:** the resolution equals the length of the shortest "word" in the defining relation. For I = ABCD, the shortest word has 4 letters, so it is Resolution IV. Notation: 2^(k−p) with a Roman-numeral subscript, for example 2⁴⁻¹_IV.

::: node center_points
name: Centre Points
type: Concept
summary: Runs at the midpoint (coded 0) of all numeric factors, added to two-level designs to test for curvature (whether the response at the centre differs from the average of the corners) and to estimate pure error without replicating every corner.
aliases: Center points, centre runs, curvature test
part_of: topic_doe_fundamentals
related: full_factorial_design, response_surface_methodology, central_composite_design
bok: IASSC 4.4
:::
```formula
Curvature = ȳ_factorial − ȳ_center ;   SS_curvature = n_F·n_C·(ȳ_F − ȳ_C)² / (n_F + n_C)
```
- **No significant curvature:** the linear (first-order plus interaction) model is adequate in this region.
- **Significant curvature:** the optimum may lie inside the region. Add axial points to build a [[central_composite_design]].

**Practical tips:** 3–5 centre points spread through the run order also monitor drift during the experiment. They cannot be run for categorical factors (instead run centres at each category level).

::: node ofat
name: One-Factor-at-a-Time (OFAT)
type: Concept
summary: The intuitive but inefficient approach of varying one factor while holding the others constant. It needs more runs for the same precision, cannot detect interactions, and can miss the true optimum, which is why designed experiments are preferred.
aliases: OFAT, one variable at a time, OVAT, change one thing at a time
part_of: topic_doe_fundamentals
contrasts_with: design_of_experiments
related: interaction_effect
:::
### Why it fails
- **Interactions are invisible.** If the best temperature depends on pressure, OFAT finds a "best" temperature at the current pressure only.
- **False optimum on a ridge:** on a diagonal ridge-shaped response, OFAT moves along the axes and stops at a point that is better than the start but far below the true peak.
- **Inefficient:** to estimate each effect with the same precision as a 2³ factorial (8 runs, each effect averaged over 4 vs 4), OFAT needs about 16 runs.

**When it is acceptable:** quick exploratory checks of a single suspected X, or when physics guarantees there are no interactions (rare).

::: node doe_planning_steps
name: Planning a Designed Experiment
type: Methodology
summary: The pre-experimental steps that decide success: define the objective, choose and validate the response measurements, select the factors and bold-but-safe levels, pick a design that matches the objective and the run budget, plan replication, blocking and randomization, prepare run sheets, and plan the analysis and confirmation.
aliases: DOE planning, experimental planning, pre-experiment checklist
part_of: topic_doe_fundamentals
uses: measurement_system_analysis, sample_size_determination
related: design_of_experiments, doe_analysis_steps
bok: ASQ CSSBB VII.A.3 · IASSC 4.3
:::
1. **Objective:** screening, characterization, optimization or robustness? What decision will the result support?
2. **Responses:** which Ys, and are they measured with an adequate gage ([[gage_rr|MSA]])? Prefer continuous responses.
3. **Factors:** brainstorm candidates (fishbone, C&E matrix, prior data). Classify them as control, noise or nuisance factors.
4. **Levels:** **bold** enough to produce detectable effects, but safe and feasible. Avoid settings that cannot be run together (or use constrained designs).
5. **Design selection:** number of factors and runs affordable, resolution needed, curvature expected (centre points), hard-to-change factors (split-plot).
6. **Replication / power:** how big an effect must be detected? ([[sample_size_determination]])
7. **Blocking and randomization:** identify nuisance sources; randomize the run order.
8. **Logistics:** run sheets, materials, people, time, data recording (record all conditions, including surprises).
9. **Dry run / pilot runs** to check feasibility.
10. **Analysis plan:** model, significance level, how to choose settings; plan **confirmation runs**.

**Most DOE failures are planning failures:** ranges too narrow, a noisy measurement system, factors changed incorrectly, or no randomization.

::: node effect_principles
name: Effect Sparsity, Hierarchy & Heredity
type: Principle
summary: Empirical principles that justify screening and fractional designs. Sparsity: only a few effects are usually important. Hierarchy: main effects tend to be larger than two-factor interactions, which tend to be larger than higher-order ones. Heredity: significant interactions usually involve factors with significant main effects.
aliases: Sparsity of effects, hierarchical ordering, effect heredity, Pareto principle of effects
part_of: topic_doe_fundamentals
related: fractional_factorial_design, normal_plot_of_effects, model_selection
:::
- **Sparsity** (a Pareto principle for effects): in a 2⁵ design with 31 possible effects, typically only a handful matter. Normal plots of effects rely on this.
- **Hierarchy:** three-factor and higher interactions are rarely large, so they can be aliased or used as an error estimate.
- **Heredity:** if AB is active, A and/or B are likely to be active too. This helps choose between aliased interactions (for example AB = CD: if A and B are large but C and D are not, attribute the effect to AB).

<!-- =========================================================== DESIGNS -->
::: node completely_randomized_design
name: Completely Randomized Design (CRD)
type: Methodology
summary: The simplest experimental design: treatments (levels of one or more factors) are assigned to experimental units entirely at random, with no blocking. A single-factor CRD is analyzed by one-way ANOVA.
aliases: CRD, one-factor experiment, single-factor design
part_of: topic_doe_designs
uses: one_way_anova, randomization
related: randomized_block_design
bok: ASQ CSSBB VII.A.4
:::
**Example:** compare 4 adhesive formulations, with 6 test joints each, in 24 runs in fully random order. Analyze with one-way ANOVA plus Tukey comparisons.

It is appropriate when the experimental units are homogeneous. If they are not (different batches, days), a [[randomized_block_design]] is more efficient.

::: node randomized_block_design
name: Randomized Complete Block Design (RCBD)
type: Methodology
summary: A design in which every treatment is applied once within each block (a homogeneous group such as a batch, day or operator), in random order within the block. Block-to-block variation is removed from the error, which improves precision.
aliases: RCBD, randomized block design, blocked design
part_of: topic_doe_designs
uses: blocking, two_way_anova
alternative_to: friedman_test
related: completely_randomized_design, latin_square_design
bok: ASQ CSSBB VII.A.4
:::
**Example:** compare 4 catalysts using 5 raw-material batches (the blocks). Each batch is split into 4 portions, one per catalyst, in random order.
- Analysis: two-way ANOVA without interaction (catalyst + batch).
- The batch effect, possibly large, no longer inflates the error, so smaller catalyst differences become detectable.

**Model:** yᵢⱼ = μ + τᵢ (treatment) + βⱼ (block) + εᵢⱼ.

::: node latin_square_design
name: Latin Square Design
type: Methodology
summary: A design that controls two nuisance sources simultaneously (rows and columns, such as operators and days) with p treatments arranged in a p × p square, so that each treatment appears exactly once in each row and each column.
aliases: Latin square
part_of: topic_doe_designs
extends: randomized_block_design
related: blocking
:::
**Example (4 methods A–D, 4 operators × 4 days):**
| | Day 1 | Day 2 | Day 3 | Day 4 |
|---|---|---|---|---|
| Op 1 | A | B | C | D |
| Op 2 | B | C | D | A |
| Op 3 | C | D | A | B |
| Op 4 | D | A | B | C |

It needs only 16 runs to compare 4 methods while removing both operator and day effects. **Assumes no interactions** between treatments, rows and columns. Randomize the assignment of rows, columns and letters.

::: node full_factorial_design
name: Full Factorial Design (2ᵏ)
type: Methodology
summary: An experiment that runs every combination of factor levels. The two-level 2ᵏ design needs 2ᵏ runs per replicate and estimates all main effects and interactions without aliasing; it is the workhorse for characterizing 2–5 factors.
aliases: 2^k factorial, two-level factorial, full factorial, general full factorial
part_of: topic_doe_designs
phase: Improve
uses: effect_estimation, center_points, randomization, replication
related: fractional_factorial_design, two_way_anova, main_effect, interaction_effect
bok: ASQ CSSBB VII.A.5 · IASSC 4.4
requires: design_of_experiments, main_effect, interaction_effect
:::
| k factors | Runs (1 replicate) | Effects estimable |
|---|---|---|
| 2 | 4 | A, B, AB |
| 3 | 8 | 3 main, 3 2FI, 1 3FI |
| 4 | 16 | 4 + 6 + 4 + 1 = 15 |
| 5 | 32 | 31 |

**Design matrix 2³ (standard order):** A = − + − + − + − +; B = − − + + − − + +; C = − − − − + + + +. The interaction columns are products of these (AB = A×B).

**Properties:** orthogonal and balanced, so each effect is estimated independently with the same precision. With centre points it checks curvature, and with replication it gives a pure error estimate.

{{example:doe_2k_full}}

::: node fractional_factorial_design
name: Fractional Factorial Design (2ᵏ⁻ᵖ)
type: Methodology
summary: A carefully chosen fraction (1/2, 1/4, …) of a full two-level factorial. It needs 2ᵏ⁻ᵖ runs, uses generators to assign extra factors to interaction columns, and trades some aliasing for large savings in runs. It is ideal for screening many factors.
aliases: Fractional factorial, 2^(k-p), half fraction, screening design
part_of: topic_doe_designs
phase: Improve, Analyze
uses: confounding_aliasing, design_resolution, effect_principles
extends: full_factorial_design
related: plackett_burman_design, definitive_screening_design
bok: ASQ CSSBB VII.A.4 · IASSC 4.5
requires: full_factorial_design, confounding_aliasing, design_resolution
:::
**Construction:** write a full factorial in k − p "base" factors, then define each extra factor as a product of base columns (the **generators**, for example E = ABCD).

| Design | Runs | Resolution | Use |
|---|---|---|---|
| 2⁴⁻¹ (D = ABC) | 8 | IV | 4 factors, cheap |
| 2⁵⁻¹ (E = ABCD) | 16 | V | 5 factors, full 2FI information |
| 2⁶⁻² | 16 | IV | 6-factor screening |
| 2⁷⁻⁴ | 8 | III | 7-factor rough screening (saturated) |

**Follow-up strategies:** **fold-over** (rerun with all signs reversed) de-aliases main effects from 2FIs in Resolution III designs. A semi-fold, or added runs, can resolve specific aliases. Keep the experiment sequential: screen, then augment.

{{example:doe_fractional}}

::: node plackett_burman_design
name: Plackett-Burman Design
type: Methodology
summary: Two-level Resolution III screening designs whose run count is a multiple of 4 (12, 20, 24, …). They screen up to N − 1 factors in N runs, with main effects partially aliased with many two-factor interactions.
aliases: PB design, Plackett Burman
part_of: topic_doe_designs
is_a: fractional_factorial_design
related: definitive_screening_design, design_resolution
:::
Published by Plackett and Burman (1946). **Example:** screen 11 factors in only **12 runs**. Each two-factor interaction is spread (partially aliased) over many main-effect columns rather than fully aliased with one. This makes the designs useful when interactions are believed small, but risky otherwise.

**Use when:** many factors, an expensive run budget, and the goal is to find the vital few for a follow-up full or fractional factorial.

::: node response_surface_methodology
name: Response Surface Methodology (RSM)
type: Methodology
summary: A collection of sequential design and modelling techniques for finding optimal settings when the response is curved. It moves toward the optimum with first-order designs and steepest ascent, then fits a second-order (quadratic) model with central composite or Box-Behnken designs and analyzes the surface.
aliases: RSM, response surface, quadratic model, contour plot
part_of: topic_doe_designs
phase: Improve
uses: central_composite_design, box_behnken_design, steepest_ascent, nonlinear_regression
developed_by: person_box
related: response_optimization, center_points
bok: ASQ CSSBB VII.A · IASSC 4.4
requires: full_factorial_design, nonlinear_regression
:::
```formula
Second-order model:  ŷ = b₀ + Σ bᵢxᵢ + Σ bᵢᵢxᵢ² + ΣΣ bᵢⱼxᵢxⱼ
Stationary point:    x* = −½ B⁻¹ b     (B = matrix of quadratic/interaction coefficients)
```
### Sequence
1. A first-order design (factorial + centre points) far from the optimum shows a large linear effect and no curvature.
2. **[[steepest_ascent|Steepest ascent]]:** move along the gradient until the response stops improving.
3. Near the optimum, curvature appears. Run a **CCD or Box-Behnken** design and fit the quadratic model.
4. **Analyze:** contour and surface plots; canonical analysis (maximum, minimum or saddle); ridge analysis.
5. **Optimize and confirm** ([[response_optimization]], [[confirmation_runs]]).

Introduced by Box and Wilson (1951) for chemical process optimization.

{{example:rsm_ccd}}

::: node central_composite_design
name: Central Composite Design (CCD)
type: Methodology
summary: The most common response-surface design. A two-level factorial (or fraction) is augmented with 2k axial (star) points at distance ±α and several centre points, so a full quadratic model can be fitted. It can be run sequentially after a factorial.
aliases: CCD, Box-Wilson design, star points, axial points, face-centered CCD
part_of: topic_doe_designs
is_a: response_surface_methodology
alternative_to: box_behnken_design
:::
| Variant | α | Levels per factor | Notes |
|---|---|---|---|
| Circumscribed (CCC) | (2ᵏ)^¼ for rotatability (1.414 for k = 2; 1.682 for k = 3) | 5 | Axial points outside the factorial cube |
| Face-centred (CCF) | 1 | 3 | Stays within the factorial ranges |
| Inscribed (CCI) | Scaled inside | 5 | When the cube limits are true limits |

**Run count (k = 3):** 8 factorial + 6 axial + about 6 centre points = **20 runs**.

**Sequential advantage:** if a factorial with centre points shows curvature, just add the axial runs (as a new block) to complete the CCD.

::: node box_behnken_design
name: Box-Behnken Design
type: Methodology
summary: A three-level response-surface design that places runs at the midpoints of the edges of the design space plus centre points, with no corner points. It fits quadratic models with fewer runs than a CCD for 3–4 factors and avoids extreme factor combinations.
aliases: BBD, Box Behnken
part_of: topic_doe_designs
is_a: response_surface_methodology
alternative_to: central_composite_design
developed_by: person_box
:::
- **k = 3:** 12 edge-midpoint runs + 3 centre points = **15 runs**. **k = 4:** 24 + 3 = 27 runs.
- **Advantages:** only 3 levels per factor; avoids running all factors at extremes simultaneously, which matters when corners are unsafe or impossible.
- **Disadvantages:** not sequential (it cannot reuse an existing factorial); poorer prediction at the corners.

Published by Box and Behnken (1960).

::: node steepest_ascent
name: Method of Steepest Ascent
type: Tool
summary: A sequential optimization technique. Using the coefficients of a fitted first-order model, it makes experimental runs along the path of greatest improvement (step sizes proportional to the coefficients) until the response stops improving, then sets up a new experiment there.
aliases: Steepest ascent, steepest descent, path of steepest ascent
part_of: topic_doe_designs
is_a: response_surface_methodology
phase: Improve
:::
**Example:** a first-order model in coded units is ŷ = 40 + 5x₁ + 2x₂. The direction is proportional to (5, 2). With a step Δx₁ = 1 coded unit, Δx₂ = 0.4. Run at (1, 0.4), (2, 0.8), (3, 1.2), … and convert to natural units. The response rises to a peak at step 4, then falls, so centre the next factorial or CCD around step 4.

::: node mixture_designs
name: Mixture Designs
type: Methodology
summary: Experimental designs for formulations in which the factors are proportions of ingredients that must sum to 1 (100%). They include simplex-lattice, simplex-centroid and extreme-vertices (constrained) designs, analyzed with Scheffé polynomial models.
aliases: Mixture experiments, simplex lattice, simplex centroid, extreme vertices, formulation DOE
part_of: topic_doe_designs
related: response_surface_methodology
:::
**Why special:** you cannot change one ingredient without changing at least one other, so ordinary factorial designs do not apply.

**Example:** a cleaning solution of surfactant (x₁), solvent (x₂) and water (x₃), with x₁ + x₂ + x₃ = 1. A **simplex-centroid** design runs the pure blends, the 50/50 blends and the 1/3–1/3–1/3 blend. Constraints such as "water ≥ 60%" lead to **extreme vertices** designs.

**Scheffé quadratic model:** ŷ = Σ bᵢxᵢ + Σ bᵢⱼxᵢxⱼ (no intercept). Blending terms show synergy or antagonism.

**Applications:** food recipes, paints and coatings, concrete, pharmaceuticals, alloys, fuels.

::: node split_plot_design
name: Split-Plot Design
type: Methodology
summary: A design with restricted randomization, used when some factors are hard or expensive to change (whole-plot factors) and others are easy to change (subplot factors). Easy-to-change factors are randomized within each setting of the hard ones, and the analysis uses two error terms.
aliases: Split plot, restricted randomization, hard-to-change factors
part_of: topic_doe_designs
related: randomization, full_factorial_design
:::
**Example:** furnace temperature (hard to change: hours to stabilize) and part coating type and orientation (easy to change). Set the furnace temperature, run all the coating and orientation combinations in random order, then change temperature, and so on.

**Critical point:** analyzing a split-plot as if it were completely randomized gives **wrong p-values**. Whole-plot effects look more significant than they are, and subplot effects less. Use split-plot analysis (mixed models with whole-plot and subplot error terms).

Origin: agricultural field trials (Fisher's era), where irrigation was applied to whole plots and varieties to sub-plots.

::: node definitive_screening_design
name: Definitive Screening Design (DSD)
type: Methodology
summary: A modern three-level screening design (Jones & Nachtsheim, 2011) with about 2k + 1 runs for k factors. Main effects are unaliased with two-factor interactions and quadratic effects, and the quadratic effects are estimable, so curvature can be detected during screening.
aliases: DSD, definitive screening
part_of: topic_doe_designs
alternative_to: plackett_burman_design, fractional_factorial_design
related: response_surface_methodology
:::
- **Example:** 6 continuous factors in **13 runs** (or 17 with extra runs for robustness).
- Main effects are orthogonal to the 2FIs and quadratic terms, so screening is not distorted by curvature.
- If only 3 factors turn out active, the DSD can often fit a full quadratic model in those 3 factors directly, which may make an RSM follow-up unnecessary.
- **Limitation:** 2FIs and quadratic effects are partially aliased with each other, which makes them hard to separate if many are active.

::: node taguchi_orthogonal_arrays
name: Taguchi Orthogonal Arrays
type: Methodology
summary: Genichi Taguchi's catalogue of standard orthogonal designs (L4, L8, L9, L12, L16, L18, L27…) used with an inner array of control factors crossed with an outer array of noise factors. Results are analyzed with signal-to-noise ratios to find robust settings.
aliases: Orthogonal arrays, L8 array, L9 array, L18, inner and outer array, Taguchi design
part_of: topic_doe_designs
developed_by: person_taguchi
uses: signal_to_noise_ratio
related: robust_design, parameter_design, fractional_factorial_design
bok: ASQ CSSBB IX.C
:::
| Array | Runs | Factors × levels |
|---|---|---|
| L4 | 4 | 3 × 2 |
| L8 | 8 | 7 × 2 |
| L9 | 9 | 4 × 3 |
| L12 | 12 | 11 × 2 (Plackett-Burman type) |
| L16 | 16 | 15 × 2 |
| L18 | 18 | 1 × 2 + 7 × 3 |
| L27 | 27 | 13 × 3 |

**Crossed arrays:** each inner-array run (control settings) is repeated under each outer-array condition (noise settings), for example an L8 inner × L4 outer = 32 runs. The S/N ratio of each inner run measures its robustness to noise.

**Critique and modern view:** many arrays are saturated Resolution III designs (interactions confounded). Statisticians prefer modelling the mean and variance separately, or combined-array designs with control × noise interactions. Taguchi's **robust design philosophy** is still widely valued ([[robust_design]]).

::: node evop
name: Evolutionary Operation (EVOP)
type: Methodology
summary: George Box's (1957) method of continuous process improvement during normal production. Small, planned changes to process variables (usually a 2² factorial with a centre point) are repeated over many cycles until effects become statistically detectable, then the operating point is moved.
aliases: EVOP, evolutionary operation
part_of: topic_doe_designs
developed_by: person_box
related: steepest_ascent, response_surface_methodology
:::
**How it works:** perturbations are kept small enough not to produce off-spec product. Each cycle runs the 5 conditions. Averages accumulate over cycles, the standard error shrinks, and once an effect is significant the "phase" moves the centre point in the better direction.

**Pros:** no production loss and operator-friendly. **Cons:** slow, and it finds only local improvements. It suits stable continuous processes (chemicals, food), where full-scale DOE is risky.

<!-- ========================================================= DOE ANALYSIS -->
::: node doe_analysis_steps
name: Analyzing a Designed Experiment (Step by Step)
type: Methodology
summary: The analysis sequence for a DOE: plot the raw data, fit the full model, identify active effects (ANOVA, Pareto or normal plots, Lenth), reduce the model while respecting hierarchy, check the residuals, interpret the main-effect and interaction plots, build the prediction equation, optimize, and confirm.
aliases: DOE analysis, analyze factorial design
part_of: topic_doe_analysis
uses: effect_estimation, normal_plot_of_effects, residual_analysis, model_selection, interaction_plot, main_effects_plot
precedes: response_optimization, confirmation_runs
bok: ASQ CSSBB VII.A.5 · IASSC 4.4
:::
1. **Look at the data:** run order plot (drift?), outliers, any run that went wrong.
2. **Fit the full model** (all main effects and interactions the design allows).
3. **Identify the active effects:** ANOVA p-values (replicated designs); [[normal_plot_of_effects|normal or half-normal plot]] or Lenth's method (unreplicated); a Pareto chart of standardized effects.
4. **Reduce the model:** drop inactive terms, keeping the **hierarchy** (the main effects of included interactions).
5. **Check the residuals** ([[residual_analysis]]); test curvature with centre points.
6. **Interpret:** [[main_effects_plot|main effects]] and [[interaction_plot|interaction plots]]; use the cube plot for 3 factors.
7. **Prediction equation:** in coded units (compare effects) and uncoded units (use in the plant).
8. **Optimize** ([[response_optimization]]), considering cost, robustness and constraints.
9. **Confirm** ([[confirmation_runs]]), then update the control plan with the new settings and tolerances.

::: node effect_estimation
name: Effect Estimation (Contrasts & Yates)
type: Tool
summary: Calculating factorial effects from the design matrix: each effect's contrast is the sum of responses at + minus the sum at −; effect = contrast ÷ (N/2); coefficient = effect ÷ 2; SS = contrast² ÷ N. Yates' algorithm organizes the calculation by hand.
aliases: Contrast, Yates algorithm, effect calculation, sum of squares of effect
part_of: topic_doe_analysis
related: main_effect, interaction_effect, full_factorial_design
phase: Improve
:::
```formula
Contrast = Σ (sign · y)        Effect = Contrast / (N/2)        Coefficient = Effect / 2
SS_effect = Contrast² / N       SE(effect) = 2σ / √N      (N = total runs)
```
**Worked 2² example** (y = 60, 72, 54, 68 in standard order):
- Contrast_A = −60 + 72 − 54 + 68 = 26, so effect A = 26/2 = **13** and SS_A = 26²/4 = 169.
- Contrast_B = −60 − 72 + 54 + 68 = −10, so effect B = **−5**.
- Contrast_AB = +60 − 72 − 54 + 68 = 2, so effect AB = **1**.

::: node normal_plot_of_effects
name: Normal & Pareto Plots of Effects (Lenth's Method)
type: Chart
summary: Graphical tools for identifying active effects, especially in unreplicated factorials. Inactive effects behave like noise and fall on a straight line through zero on a normal (or half-normal) probability plot; active effects fall off the line. Lenth's pseudo standard error gives a reference margin for Pareto charts.
aliases: Normal plot of effects, half-normal plot, Pareto chart of effects, Lenth PSE, Daniel plot
part_of: topic_doe_analysis
uses: normal_probability_plot, effect_principles
related: doe_analysis_steps
phase: Improve
:::
```formula
s₀ = 1.5 × median|effects|      PSE = 1.5 × median{ |effects| : |effect| < 2.5 s₀ }
Margin of error ME = t_{0.975, m/3} × PSE     (m = number of effects)
```
Cuthbert Daniel (1959) proposed normal plots of effects. Russell Lenth (1989) proposed the PSE. In a Pareto chart of standardized effects, bars crossing the reference line (based on the t critical value) are considered significant. Both methods rely on [[effect_principles|effect sparsity]].

::: node main_effects_plot
name: Main Effects Plot
type: Chart
summary: A plot of the mean response at each level of each factor, connected by lines. Steeper lines indicate larger main effects. It is interpreted alone only when no important interactions are present.
aliases: Main effect plot, factor plot
part_of: topic_doe_analysis
related: main_effect, interaction_plot
phase: Improve
:::
**Reading it:** a flat line means no effect. A steep line means a big effect, with the direction showing which level raises Y. Plot all the factors on the same Y scale to compare effect sizes visually.

**Caution:** if a strong interaction exists, the average "main effect" may hide the fact that the factor helps at one level of another factor and hurts at the other. Check the [[interaction_plot]] first.

::: node interaction_plot
name: Interaction Plot
type: Chart
summary: A plot of the mean response for each level of one factor, with separate lines for each level of a second factor. Parallel lines indicate no interaction; non-parallel lines indicate an interaction; crossing lines indicate a strong (qualitative) interaction.
aliases: Interaction chart, two-way interaction plot
part_of: topic_doe_analysis
related: interaction_effect, two_way_anova, main_effects_plot
phase: Improve
:::
| Pattern | Meaning |
|---|---|
| Parallel lines | No interaction: the effects are additive |
| Converging or diverging lines | Interaction: the effect size of A depends on B |
| Crossing lines | Strong interaction: even the *direction* of A's effect depends on B |

**Example:** for coating adhesion, the effect of cure temperature is large with primer type 1 and negligible with primer type 2. The lines diverge, so the best temperature depends on the primer.

::: node response_optimization
name: Response Optimization & Desirability
type: Tool
summary: Using the fitted model(s) to find factor settings that best meet response goals (maximize, minimize or hit a target), for one or several responses at once. Tools include contour overlays and the Derringer-Suich desirability function, which combines individual desirabilities into a geometric mean.
aliases: Desirability function, multiple response optimization, overlaid contour plot, optimizer
part_of: topic_doe_analysis
phase: Improve
related: response_surface_methodology, robust_design
:::
```formula
Individual desirability dᵢ ∈ [0, 1] (0 = unacceptable, 1 = ideal)
Composite desirability D = (d₁^w₁ · d₂^w₂ · … · dₘ^wₘ)^(1/Σwᵢ)
```
**Example:** maximize tensile strength (d₁) while keeping cost below a limit (d₂) and hitting a target elongation (d₃). The optimizer finds the settings with the highest D. Then check:
- **robustness:** is the optimum on a flat plateau or a sharp peak? Prefer flat regions;
- **feasibility and cost** of the settings;
- the **prediction interval** at the optimum.

Overlaid contour plots show the "sweet spot" where all the responses meet their specifications simultaneously.

::: node confirmation_runs
name: Confirmation Runs
type: Tool
summary: Additional experimental runs at the chosen optimal settings to verify that the response matches the model's prediction (it falls within the prediction interval). They validate the model before full implementation.
aliases: Confirmation experiment, verification runs, validation runs
part_of: topic_doe_analysis
phase: Improve
related: pilot_study, confidence_vs_prediction_intervals
bok: IASSC 4.4
:::
**Procedure:** run 3–10 (or more) trials at the recommended settings under normal conditions, with normal operators and materials. Compare the average with the model's prediction and **prediction interval**.

- **Within the interval:** the model is confirmed. Proceed to the pilot and implementation.
- **Outside the interval:** the model is inadequate (missing interaction or curvature, an aliased effect, uncontrolled noise, or a changed process). Investigate before rolling out.

Confirmation runs protect against acting on chance findings, especially after screening many effects ([[multiple_comparisons_problem]]).

<!-- ======================================================= IMPLEMENTATION -->
::: node pilot_study
name: Pilot Study
type: Tool
summary: A small-scale, time-limited implementation of a solution in the real environment, to verify that it achieves the expected improvement (statistically), uncover unforeseen problems, refine procedures and build acceptance before full rollout.
aliases: Pilot, pilot test, trial implementation, proof of concept
part_of: topic_implementation
phase: Improve
uses: hypothesis_testing, run_chart, control_chart
precedes: implementation_plan
related: confirmation_runs, pdca
bok: ASQ CSSBB VII.C.1
:::
### Plan the pilot
- **Scope:** one line, one shift, one clinic, one customer group. Representative, but limited risk.
- **Duration:** long enough to see normal variation (several weeks, all shifts and products).
- **Success criteria** defined in advance: the expected improvement in Y, no harm to secondary metrics.
- **Data collection:** the same operational definitions as the baseline; a control or comparison group if possible.
- **Support:** training, job aids, the team on site, a rollback plan.

### Evaluate
- Before/after **hypothesis tests** ([[two_sample_t_test|2-sample t]], [[two_proportion_test|2-proportion]], [[mann_whitney_test|Mann-Whitney]]) and a **control chart** with the phase change marked.
- Practical significance, unintended consequences, user feedback, cost.
- **Decide:** scale up, adjust and re-pilot, or abandon.

**Watch for the Hawthorne effect** (extra attention during a pilot improves results temporarily). Keep monitoring after the team leaves.

::: node discrete_event_simulation
name: Discrete-Event Simulation
type: Tool
summary: Computer modelling of a process as a sequence of events over time (arrivals, service, queues, resource use) with random variation, to test what-if scenarios (staffing, layout, scheduling, WIP limits) and predict lead times and utilization before changing the real system.
aliases: DES, process simulation, simulation modelling, SimPy, Arena
part_of: topic_implementation
phase: Analyze, Improve
uses: probability_distributions, monte_carlo_simulation
related: littles_law, theory_of_constraints, lean_healthcare
bok: ASQ CSSBB VII.C.2
:::
### Steps
1. Define the questions and the KPIs (lead time, queue length, utilization, throughput).
2. Map the process flow and logic (routing, priorities, resources).
3. Collect input data and fit distributions (arrivals: often Poisson/exponential; service times: lognormal or Weibull).
4. Build the model (Arena, Simul8, FlexSim, AnyLogic, or Python SimPy).
5. **Verify** (the model does what you intend) and **validate** (it reproduces the current-state metrics).
6. Run scenarios with multiple replications, and compare them statistically.
7. Recommend, pilot and implement.

**Example:** an emergency department simulation shows that adding a "fast track" for low-acuity patients at peak hours cuts the median waiting time far more than adding a doctor overnight, a change that would have been expensive to discover by trial and error ([[project_ed_wait_time]]).

::: node monte_carlo_simulation
name: Monte Carlo Simulation
type: Tool
summary: Estimating the distribution of an output by repeatedly sampling random values of uncertain inputs from their probability distributions and computing the output many times. It is used for tolerance stack-ups, schedule and cost risk, financial benefits and yield prediction.
aliases: Monte Carlo, stochastic simulation, probabilistic simulation
part_of: topic_implementation
phase: Improve
uses: probability_distributions, uniform_distribution
related: tolerance_stackup, pert, cost_benefit_analysis, discrete_event_simulation
requires: probability_distributions
:::
### Steps
1. Build the transfer function Y = f(X₁, …, Xₖ) (an equation, a spreadsheet, or a DOE/regression model).
2. Assign each uncertain X a distribution (normal, triangular, uniform, lognormal) and, where needed, correlations.
3. Draw random values and compute Y. Repeat 10,000+ times.
4. Analyze the distribution of Y: mean, percentiles, P(Y > spec), sensitivity (which X drives the variance in Y).

**Uses:** assembly tolerance stack-ups ([[tolerance_stackup]]), project completion probability (instead of [[pert|PERT]]'s single critical path), NPV risk ([[cost_benefit_analysis]]), predicted capability of a new process ([[dfss|DFSS]]).

{{example:monte_carlo_leadtime}}

::: node implementation_plan
name: Implementation Plan
type: Tool
summary: The detailed plan for rolling out the selected and piloted solution: tasks, owners, timeline, resources, training, communication, documentation and IT changes, risk mitigation, contingency or rollback, and the metrics that will confirm success.
aliases: Rollout plan, deployment plan, action plan
part_of: topic_implementation
phase: Improve
uses: gantt_chart, raci_matrix, pdpc, training_plan, communication_plan
precedes: control_plan
bok: ASQ CSSBB VII.C
:::
### Checklist
- **What changes:** process steps, settings, equipment, layout, IT systems, documents.
- **Who:** owners for each task (RACI), process owner involvement.
- **When:** a schedule with milestones; phased rollout (line by line, site by site) vs big bang.
- **People:** training ([[training_plan]]), communication ([[communication_plan]]), resistance management ([[stakeholder_analysis]]).
- **Risks:** a solution FMEA or [[pdpc|PDPC]], contingency and rollback criteria.
- **Measurement:** how success is monitored during rollout (control charts, KPIs), and the hand-off to the [[control_plan]].
- **Resources and budget**, and the approvals needed (quality, regulatory, safety).

::: node risk_analysis_mitigation
name: Risk Analysis & Mitigation (Solutions)
type: Tool
summary: Identifying and evaluating the risks that a proposed solution introduces (safety, quality, regulatory, operational, schedule, people), estimating their likelihood and impact, and applying mitigation through the hierarchy of controls, then monitoring the residual risk.
aliases: Solution risk assessment, risk matrix, hierarchy of controls, residual risk
part_of: topic_implementation
phase: Improve
uses: fmea, pdpc
related: project_risk_management, poka_yoke
bok: ASQ CSSBB VII.C
:::
### Risk matrix
Score likelihood (1–5) × impact (1–5). Address red items (high × high) before implementation and amber items with mitigation, and accept or monitor the green ones.

### Hierarchy of controls (from occupational safety, useful for any risk)
1. **Elimination:** remove the hazard or failure mode entirely.
2. **Substitution:** replace it with something less risky.
3. **Engineering controls:** guards, interlocks, [[poka_yoke|mistake-proofing]], automation.
4. **Administrative controls:** procedures, training, signage, checklists.
5. **Personal protective equipment / inspection:** the last line of defence.

**For each mitigation:** an owner, a due date, and verification that it works. Re-rate the residual risk, and feed the remaining risks into the [[control_plan]].
