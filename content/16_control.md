<!-- domain: control -->
# Control Phase

<!-- ===================================================== SPC FUNDAMENTALS -->
::: node statistical_process_control
name: Statistical Process Control (SPC)
type: Methodology
summary: Using statistical methods, chiefly control charts, to monitor a process over time, distinguish common-cause from special-cause variation, signal when action is needed (and when it is not), and so maintain stability, prevent defects and provide data for improvement.
aliases: SPC, statistical process control
part_of: topic_spc_fundamentals
phase: Measure, Control
developed_by: person_shewhart
uses: control_chart, rational_subgrouping, control_chart_selection, western_electric_rules, ocap
detects: special_cause_variation
related: process_stability, control_plan, tampering
bok: ASQ CSSBB VIII.A · IASSC 5.2
:::
### Objectives
- **Monitor** process performance in real time and detect shifts, trends and unusual events quickly.
- **Separate signal from noise:** react to special causes, and leave common-cause variation alone (avoiding [[tampering]]).
- **Prevent** defects by catching the process drifting before it produces out-of-specification output.
- **Reduce variation**, since each investigated signal is a learning opportunity.
- **Provide evidence** of stability, which is a prerequisite for capability claims and sustained gains.

### Deploying SPC in a Control phase
1. Choose what to chart: the critical **Xs** (process inputs, for prevention) and the key **Ys** (outputs, for verification), from the FMEA and control plan.
2. Validate the measurement system ([[measurement_system_reanalysis]]).
3. Design [[rational_subgrouping|rational subgroups]] and the sampling frequency.
4. Select the chart ([[control_chart_selection]]).
5. Compute limits from stable data ([[phase_i_phase_ii|Phase I]]); agree on the run rules.
6. Write the [[ocap|out-of-control action plan]] and train the people who plot and react.
7. Monitor (Phase II), review the charts in tiered meetings, and recalculate the limits only after verified process changes.

::: node control_chart
name: Control Chart
type: Chart
summary: A time-ordered plot of a process statistic (individual values, subgroup averages, ranges, proportions, counts) with a centre line and upper and lower control limits set at about ±3 standard errors of the plotted statistic. Points beyond the limits or non-random patterns signal special causes.
aliases: Shewhart chart, process behaviour chart, control chart
part_of: topic_spc_fundamentals
developed_by: person_shewhart
uses: control_limits
detects: special_cause_variation
is_a: seven_basic_quality_tools
related: run_chart, control_chart_selection, western_electric_rules
bok: ASQ CSSBB VIII.A.3 · IASSC 5.2
requires: variation, common_cause_variation, special_cause_variation, control_limits
phase: Measure, Control
:::
### Anatomy
- **Centre line (CL):** the process average of the plotted statistic.
- **UCL / LCL:** CL ± 3σ of the plotted statistic (computed from the data, not the specifications).
- **Zones** (for run rules): A = 2–3σ, B = 1–2σ, C = 0–1σ on each side.
- **Time axis:** subgroups or individual observations in production order.
- Annotations: process changes, phase lines, notes on investigated signals.

### Two mistakes a control chart helps you avoid (Deming)
1. Reacting to a common-cause outcome as if it were special ([[tampering]]).
2. Failing to react to a special cause.

Three-sigma limits balance the economic costs of these two mistakes for most processes. Donald Wheeler calls control charts **process behaviour charts** to emphasize that they characterize the process.

::: node control_limits
name: Control Limits
type: Concept
summary: The boundaries of common-cause variation for a plotted statistic, typically the centre line ± 3 standard errors of that statistic, computed from process data. They represent the voice of the process and are not specification limits.
aliases: UCL, LCL, natural process limits, 3-sigma limits, trial control limits
part_of: topic_spc_fundamentals
contrasts_with: specification_limits
uses: control_chart_constants, empirical_rule
related: voice_of_process, phase_i_phase_ii
requires: standard_deviation, empirical_rule
:::
```formula
General form:   UCL / LCL = Centre line ± 3 × (standard error of the plotted statistic)
X̄ chart:  X̿ ± A₂R̄      I chart: X̄ ± 2.66 MR̄      p chart: p̄ ± 3√(p̄(1 − p̄)/n)
```
### Rules for limits
- Compute them from **20–25+ subgroups** (or 20–30+ individual values) of stable process data. Treat earlier limits as "trial".
- Estimate σ from **within-subgroup** variation (R̄, s̄, MR̄), **not** the overall standard deviation. Otherwise shifts inflate the limits and hide themselves.
- **Recalculate** only when a verified, deliberate process change has occurred (and mark the new phase), not every month by habit.
- A negative LCL is set to 0 (or no LCL) for non-negative quantities.

::: node control_vs_spec_limits
name: Control Limits vs Specification Limits
type: Concept
summary: Control limits come from the process (what it does) and judge stability. Specification limits come from the customer (what is required) and judge conformance. Mixing them up causes wrong decisions; comparing them is the job of capability analysis.
aliases: Control limits versus specification limits, voice of process vs voice of customer
part_of: topic_spc_fundamentals
related: control_limits, specification_limits, process_capability, voice_of_process
:::
| | Control limits | Specification limits |
|---|---|---|
| Source | Process data (calculated) | Customer / engineering (decided) |
| Voice | Voice of the process | Voice of the customer |
| Question answered | Is the process **stable** (predictable)? | Is the product **acceptable**? |
| Applies to | The plotted statistic (averages, ranges, individuals, p…) | Individual units |
| When they change | When the process changes | When the requirements change |

**Classic error:** drawing the specification limits on an X̄ chart. Averages vary less than individuals (σ/√n), so a stable process can have **averages** comfortably within the specifications while many **individual** parts are out of specification.

### Four possible states (after Wheeler)
| | Conforming (capable) | Producing nonconforming |
|---|---|---|
| **In control** | Ideal state | Threshold state: needs a system change (DMAIC) |
| **Out of control** | Brink of chaos: conforming for now, by luck | State of chaos: fix the special causes first |

::: node process_stability
name: Process Stability (Statistical Control)
type: Concept
summary: A process is stable, or in statistical control, when only common-cause variation is present, so its output is predictable within limits over time. Stability is shown by a control chart with no out-of-control signals and is a prerequisite for capability analysis and valid prediction.
aliases: In statistical control, stable process, predictability, in control
part_of: topic_spc_fundamentals
uses: control_chart
related: common_cause_variation, special_cause_variation, process_capability, control_vs_spec_limits
bok: IASSC 2.4
requires: control_chart
:::
**Stable ≠ good.** A stable process can be consistently bad: stable but not capable, the "threshold state". Stability means predictable.

**Why stability first?**
- Capability indices predict future performance only if the process will behave tomorrow as it did today.
- Hypothesis tests comparing "before vs after" assume each period is internally stable.
- The improvements of a project can be demonstrated convincingly only against a stable baseline.

**How to judge it:** at least 20–25 subgroups plotted on an appropriate chart, with no rule violations ([[western_electric_rules]]), and process knowledge that no changes occurred during the period.

::: node rational_subgrouping
name: Rational Subgrouping
type: Concept
summary: Organizing samples into subgroups so that variation within a subgroup reflects only common causes (for example consecutive units produced under the same conditions), while special causes appear as differences between subgroups. It determines what a control chart can detect.
aliases: Rational subgroups, subgroup selection, subgrouping strategy
part_of: topic_spc_fundamentals
related: within_vs_overall_sigma, families_of_variation, xbar_r_chart, sampling_methods
bok: ASQ CSSBB VIII.A.2 · IASSC 5.2
:::
### Guidelines
- Take **consecutive** units (for example 5 in a row) at intervals. Within-subgroup variation is then short-term noise, and the chart detects shifts between intervals.
- Do **not** mix different streams (cavities, spindles, heads, operators) inside one subgroup. Chart them separately, or use stratification-aware charts.
- Choose the **frequency** to catch shifts before much bad product is made (more often when the process changes often).
- Subgroup size: **4–5** is typical for X̄-R. Larger subgroups detect smaller shifts.

### What goes wrong with irrational subgroups
| Mistake | Effect on the chart |
|---|---|
| One part from each of 4 cavities in each subgroup | Within-subgroup range includes cavity differences → limits too wide → points **hug the centre line** (stratification pattern); real shifts are missed |
| Subgroup collected over a whole shift | Within variation includes drift → limits too wide → insensitive |
| Subgroups that differ by design (different products) | False signals |

Every chart answers the question "is the variation **between** subgroups larger than the variation **within** them?" Rational subgrouping decides which sources of variation go where.

::: node western_electric_rules
name: Western Electric Rules
type: Concept
summary: The zone-based run rules from the Western Electric Statistical Quality Control Handbook (1956) for detecting special causes: 1 point beyond 3σ; 2 of 3 consecutive points beyond 2σ on the same side; 4 of 5 consecutive beyond 1σ on the same side; 8 consecutive points on one side of the centre line.
aliases: WE rules, zone rules, run rules, supplementary run rules
part_of: topic_spc_fundamentals
developed_by: org_bell_labs
detects: special_cause_variation
related: nelson_rules, average_run_length, event_1956_western_electric_handbook
bok: ASQ CSSBB VIII.A.4
:::
| Rule | Pattern (same side of the centre line for rules 2–4) | Typical cause |
|---|---|---|
| 1 | One point beyond Zone A (3σ) | A large, sudden special cause |
| 2 | 2 of 3 consecutive points in Zone A or beyond | A shift in the mean |
| 3 | 4 of 5 consecutive points in Zone B or beyond | A smaller sustained shift |
| 4 | 8 consecutive points on one side of the centre line | A sustained shift |

**Trade-off:** each added rule increases sensitivity to small shifts but also increases false alarms. With rule 1 alone the in-control ARL is about 370. With all four rules it falls to about 90. Choose the rules deliberately, and write them into the [[ocap|OCAP]].

::: node nelson_rules
name: Nelson Rules
type: Concept
summary: Lloyd Nelson's (1984) eight tests for special causes, used by many SPC software packages. They extend the Western Electric rules with tests for trends (6 points rising or falling), oscillation (14 alternating), stratification (15 in Zone C) and mixtures (8 beyond Zone C on either side).
aliases: Nelson tests, 8 tests for special causes
part_of: topic_spc_fundamentals
detects: special_cause_variation
related: western_electric_rules
:::
| Test | Pattern | Suggests |
|---|---|---|
| 1 | 1 point beyond 3σ | Special cause |
| 2 | 9 points in a row on the same side of the centre line | Shift |
| 3 | 6 points in a row steadily increasing or decreasing | Trend (wear, drift) |
| 4 | 14 points in a row alternating up and down | Over-control, two alternating streams |
| 5 | 2 of 3 points beyond 2σ (same side) | Shift |
| 6 | 4 of 5 points beyond 1σ (same side) | Smaller shift |
| 7 | 15 points in a row within 1σ (either side) | Stratification: limits too wide (mixed streams in subgroups) |
| 8 | 8 points in a row beyond 1σ (either side) | Mixture of two distributions |

::: node phase_i_phase_ii
name: Phase I vs Phase II SPC
type: Concept
summary: Phase I is the retrospective analysis of historical data to establish whether the process was stable and to compute reliable control limits (removing explained special causes). Phase II is prospective, real-time monitoring of new data against those fixed limits.
aliases: Phase 1 phase 2 SPC, trial limits, retrospective vs prospective
part_of: topic_spc_fundamentals
related: control_limits, average_run_length
:::
### Phase I
1. Collect 20–25+ subgroups.
2. Compute trial limits and look for signals.
3. Investigate each signal. If an assignable cause is found and fixed, remove the point and recompute.
4. Repeat until the remaining data are stable. Unexplained signals stay in.

### Phase II
- Freeze the limits. Plot new data as it arrives. React to signals with the [[ocap|OCAP]].
- Revise the limits only after a documented, verified process change (show a new phase on the chart).

**In DMAIC:** Measure is mostly Phase I (baseline stability). Control is Phase II, using limits from the improved process after the pilot or verification.

::: node average_run_length
name: Average Run Length (ARL)
type: Metric
summary: The expected number of points plotted before a control chart signals. In-control ARL (ARL₀) should be large, to avoid false alarms (about 370 for a 3σ Shewhart rule-1 chart). Out-of-control ARL (ARL₁) should be small, to detect real shifts quickly.
aliases: ARL, ARL0, ARL1, chart sensitivity
part_of: topic_spc_fundamentals
related: type_i_error, type_ii_error, ewma_chart, cusum_chart
phase: Control
:::
```formula
ARL = 1 / p,    p = probability that a single point signals
X̄ chart, mean shift δσ, subgroup size n:   p = Φ(−3 + δ√n) + Φ(−3 − δ√n)
```
| Situation | p | ARL |
|---|---|---|
| In control, rule 1 only | 0.0027 | **≈ 370** |
| Individuals chart, 1σ shift | 0.0228 | **≈ 44** |
| X̄ chart n = 5, 1σ shift (δ√n = 2.24) | 0.222 | **≈ 4.5** |
| Individuals chart, 2σ shift | 0.159 | ≈ 6.3 |

**Lesson:** Shewhart individuals charts are slow to detect small shifts (1σ). Use subgrouping, supplementary rules, or [[ewma_chart|EWMA]] and [[cusum_chart|CUSUM]] charts when small shifts matter.

::: node control_chart_selection
name: Control Chart Selection
type: Tool
summary: Choosing the right control chart from the data type (continuous vs attribute), the subgroup size, whether defectives or defects are counted, constant vs variable sample sizes, and special situations (small shifts, short runs, rare events, correlated variables, overdispersion).
aliases: Which control chart, control chart decision tree, chart selection flowchart
part_of: topic_spc_fundamentals
phase: Measure, Control
uses: data_types
related: control_chart, test_selection_roadmap
bok: ASQ CSSBB VIII.A.3 · IASSC 5.2
:::
| Data | Situation | Chart |
|---|---|---|
| Continuous | Individual values (n = 1): slow processes, transactions, batches | [[imr_chart|I-MR]] |
| Continuous | Subgroups n = 2–9 | [[xbar_r_chart|X̄-R]] |
| Continuous | Subgroups n ≥ 10, or variable n | [[xbar_s_chart|X̄-S]] |
| Continuous | Operators plotting by hand, no calculation | [[median_chart|Median chart]] |
| Continuous | Small sustained shifts matter | [[ewma_chart|EWMA]], [[cusum_chart|CUSUM]] |
| Continuous | Many part numbers, short runs | [[short_run_spc|DNOM / Z-MR]] |
| Continuous | Within-subgroup variation not representative (batch processes) | [[three_way_chart|I-MR-R/S (three-way)]] |
| Continuous | Several correlated characteristics | [[hotelling_t2_chart|Hotelling T²]] |
| Attribute: defectives (binomial) | Constant n | [[np_chart|np]] |
| Attribute: defectives (binomial) | Variable n | [[p_chart|p]] |
| Attribute: defects (Poisson) | Constant area of opportunity | [[c_chart|c]] |
| Attribute: defects (Poisson) | Variable area of opportunity | [[u_chart|u]] |
| Attribute | Very large n, overdispersion (too many signals) | [[laney_p_prime_chart|Laney p′ / u′]] |
| Rare events | Counts or time between events | [[g_chart|g / t charts]] |

::: node ocap
name: Out-of-Control Action Plan (OCAP)
type: Tool
summary: A predefined, step-by-step flowchart of the actions to take when a control chart signals: verify the signal and the measurement, contain the affected product, investigate likely causes using a checklist, correct, document and escalate. Responses are fast and consistent and do not depend on individual judgment.
aliases: OCAP, out of control action plan, reaction plan for SPC
part_of: topic_spc_fundamentals
phase: Control
is_a: response_plan
related: control_plan, western_electric_rules, special_cause_variation
bok: ASQ CSSBB VIII.A
:::
### Example: OCAP for a coating-thickness X̄-R chart
1. **Signal:** a point beyond the limits, or a run-rule violation.
2. **Verify:** re-measure the subgroup. Gage check OK? Data entry correct? If it was a false alarm, record it and continue.
3. **Contain:** quarantine the product made since the last in-control subgroup and notify the shift lead.
4. **Investigate,** following the checklist built from the FMEA and past signals, most likely first:
   - (a) pump pressure within 2.0–2.4 bar?
   - (b) viscosity of the new lot within specification?
   - (c) nozzle clogged? (visual check)
   - (d) line speed setpoint changed?
5. **Correct** the cause found. Re-sample 3 subgroups to confirm the return to control.
6. **Disposition** the quarantined product: measure 100% or release.
7. **Document** it in the chart log (cause, action, person).
8. **Escalate** to the process engineer if no cause is found within 30 minutes, or if the signal repeats within 24 hours.

A good OCAP grows over time: each newly discovered cause is added to the checklist, which builds process knowledge.

::: node control_chart_constants
name: Control Chart Constants (A₂, D₃, D₄, d₂, c₄, A₃, B₃, B₄)
type: Concept
summary: Tabulated factors, depending on subgroup size n, that convert average ranges or standard deviations into control limits and estimates of σ: d₂ and c₄ (unbiasing constants), A₂, D₃, D₄ (X̄-R charts), A₃, B₃, B₄ (X̄-S charts) and E₂ = 3/d₂ for individuals.
aliases: Control chart factors, d2, c4, A2, D3, D4, A3, B3, B4, E2
part_of: topic_spc_fundamentals
related: xbar_r_chart, xbar_s_chart, imr_chart, within_vs_overall_sigma
:::
```formula
σ̂ = R̄/d₂ = s̄/c₄      A₂ = 3/(d₂√n)      A₃ = 3/(c₄√n)      E₂ = 3/d₂ (= 2.66 for n = 2)
D₃, D₄ = 1 ∓ 3·d₃/d₂ (truncated at 0)      B₃, B₄ = 1 ∓ 3·√(1 − c₄²)/c₄
```
{{example:chart_constants}}

<!-- ======================================================= VARIABLES CHARTS -->
::: node imr_chart
name: Individuals & Moving Range (I-MR) Chart
type: Chart
summary: A control-chart pair for individual measurements (subgroup size 1). The I chart plots each value with limits X̄ ± 2.66·MR̄; the MR chart plots the absolute differences between consecutive values with UCL = 3.267·MR̄. It is used for slow, batch or transactional processes.
aliases: I-MR, XmR, individuals chart, X-MR chart, process behaviour chart
part_of: topic_variables_charts
is_a: control_chart
uses: control_chart_constants
related: ewma_chart, run_chart
bok: ASQ CSSBB VIII.A.3 · IASSC 5.2
requires: control_chart
phase: Measure, Control
:::
```formula
MRᵢ = |xᵢ − xᵢ₋₁|      σ̂ = MR̄ / 1.128
I chart:  CL = x̄,  UCL/LCL = x̄ ± 2.66 MR̄
MR chart: CL = MR̄,  UCL = 3.267 MR̄,  LCL = 0
```
**Use it when:** one measurement per period (daily cost, weekly complaints, each batch's assay), destructive or expensive tests, transactional cycle times, low-volume processes.

**Cautions:** individuals charts are sensitive to strong non-normality (for example very skewed times), so consider a transformation or a more robust approach. They are slow for small shifts ([[average_run_length]]). Do not use the overall standard deviation for the limits.

{{example:imr_chart_example}}

::: node xbar_r_chart
name: X̄-R Chart (Average and Range Chart)
type: Chart
summary: A control-chart pair for continuous data in small rational subgroups (typically n = 2–9, most often 4–5). The X̄ chart monitors the process centre (X̿ ± A₂R̄); the R chart monitors the within-subgroup spread (D₃R̄ to D₄R̄).
aliases: Xbar-R, X-bar R chart, average and range chart
part_of: topic_variables_charts
is_a: control_chart
uses: control_chart_constants, rational_subgrouping, central_limit_theorem
related: xbar_s_chart, within_vs_overall_sigma
bok: ASQ CSSBB VIII.A.3 · IASSC 5.2
requires: control_chart, rational_subgrouping, central_limit_theorem, control_chart_constants
phase: Measure, Control
:::
```formula
X̄ chart:  CL = X̿,   UCL/LCL = X̿ ± A₂ R̄
R chart:  CL = R̄,   UCL = D₄ R̄,   LCL = D₃ R̄       (n = 5: A₂ = 0.577, D₃ = 0, D₄ = 2.114)
```
### Reading the pair
- **Read the R chart first.** If the spread is unstable, the X̄ limits (based on R̄) are not meaningful.
- **X̄ chart signals** mean the process centre moved (setup, material, temperature).
- **R chart signals** mean the consistency changed (wear, loose fixture, a new operator, a mixed stream).

**Why averages?** By the [[central_limit_theorem|CLT]], X̄ is close to normal even if the individuals are not, and subgroup averages are more sensitive to shifts than individual values.

{{example:xbar_r_example}}

::: node xbar_s_chart
name: X̄-S Chart (Average and Standard Deviation Chart)
type: Chart
summary: Like the X̄-R chart but uses the subgroup standard deviation instead of the range. It is preferred for larger subgroups (n ≥ 10) or variable subgroup sizes: X̿ ± A₃s̄ for averages, and B₃s̄ to B₄s̄ for standard deviations.
aliases: Xbar-S, X-bar S chart, average and standard deviation chart
part_of: topic_variables_charts
is_a: control_chart
uses: control_chart_constants
alternative_to: xbar_r_chart
bok: ASQ CSSBB VIII.A.3 · IASSC 5.2
phase: Measure, Control
:::
```formula
X̄ chart: X̿ ± A₃ s̄        S chart: LCL = B₃ s̄, UCL = B₄ s̄        σ̂ = s̄ / c₄
(n = 10: A₃ = 0.975, B₃ = 0.284, B₄ = 1.716, c₄ = 0.9727)
```
The standard deviation uses all n values, whereas the range uses only the two extremes, so it is more efficient for larger n. It is common with automated data collection (for example 10 parts measured per subgroup by an in-line gauge).

::: node median_chart
name: Median Chart
type: Chart
summary: A control chart that plots subgroup medians (often with all individual values shown), with limits from the median of medians ± Ã₂R̄. It is easy for operators to use without calculation, but statistically less efficient than the X̄ chart.
aliases: Median chart, X-tilde chart
part_of: topic_variables_charts
is_a: control_chart
alternative_to: xbar_r_chart
phase: Measure, Control
:::
```formula
CL = median of subgroup medians (or average of medians);   limits = CL ± Ã₂ R̄   (n = 5: Ã₂ ≈ 0.691)
```
Operators can plot it directly: mark all 5 readings, circle the middle one. Odd subgroup sizes (3, 5) make the median obvious. It is less sensitive than X̄ and needs about 20% more data for equivalent power.

<!-- ======================================================= ATTRIBUTE CHARTS -->
::: node p_chart
name: p Chart (Proportion Defective)
type: Chart
summary: An attribute control chart for the proportion of defective (nonconforming) units per subgroup, based on the binomial distribution. Limits p̄ ± 3√(p̄(1 − p̄)/nᵢ) vary with subgroup size, so it handles variable sample sizes.
aliases: p chart, fraction defective chart, proportion chart
part_of: topic_attribute_charts
is_a: control_chart
uses: binomial_distribution
related: np_chart, laney_p_prime_chart, attribute_capability
bok: ASQ CSSBB VIII.A.3 · IASSC 5.2
requires: control_chart, binomial_distribution
phase: Measure, Control
:::
```formula
p̄ = Σ defectives / Σ inspected        UCLᵢ, LCLᵢ = p̄ ± 3 √( p̄(1 − p̄) / nᵢ )   (LCL ≥ 0)
```
**Use it for:** % late deliveries per day (different daily volumes), % defective invoices per week, % first-pass failures per lot.

**Tips:** subgroup sizes should be large enough that n·p̄ ≥ about 5 (otherwise most points are 0). If many points fall outside the limits with very large n, suspect **overdispersion**, and use the [[laney_p_prime_chart|Laney p′ chart]].

{{example:p_chart_example}}

::: node np_chart
name: np Chart (Number Defective)
type: Chart
summary: An attribute control chart for the number of defective units per subgroup when all subgroups have the same size n. Limits are np̄ ± 3√(np̄(1 − p̄)).
aliases: np chart, number defective chart
part_of: topic_attribute_charts
is_a: control_chart
uses: binomial_distribution
alternative_to: p_chart
phase: Measure, Control
:::
```formula
CL = n p̄        UCL/LCL = n p̄ ± 3 √( n p̄ (1 − p̄) )
```
**Example:** 200 units inspected per shift; p̄ = 0.03 gives CL = 6, UCL = 6 + 3√(5.82) = **13.2** and LCL = 6 − 7.2 < 0, so LCL = 0. Operators can plot raw counts without computing percentages.

::: node c_chart
name: c Chart (Count of Defects)
type: Chart
summary: An attribute control chart for the number of defects (nonconformities) per inspection unit when the area of opportunity is constant, based on the Poisson distribution, with limits c̄ ± 3√c̄.
aliases: c chart, count chart, defects chart
part_of: topic_attribute_charts
is_a: control_chart
uses: poisson_distribution
alternative_to: u_chart
requires: control_chart, poisson_distribution
phase: Measure, Control
:::
```formula
CL = c̄        UCL/LCL = c̄ ± 3 √c̄      (LCL ≥ 0)
```
**Example:** paint defects per car body (same body size), with c̄ = 4.2. UCL = 4.2 + 3 × 2.05 = **10.35**; LCL = 0. A body with 12 defects signals.

The inspection unit (one body, 100 m of cable, one invoice) must stay the same. Otherwise, use a [[u_chart]].

::: node u_chart
name: u Chart (Defects per Unit)
type: Chart
summary: An attribute control chart for the average number of defects per unit when the area of opportunity varies between subgroups, based on the Poisson distribution. Limits ū ± 3√(ū/nᵢ) vary with subgroup size.
aliases: u chart, defects per unit chart, DPU chart
part_of: topic_attribute_charts
is_a: control_chart
uses: poisson_distribution, dpu
alternative_to: c_chart
related: laney_p_prime_chart
requires: c_chart
phase: Measure, Control
:::
```formula
uᵢ = cᵢ / nᵢ        ū = Σcᵢ / Σnᵢ        UCLᵢ, LCLᵢ = ū ± 3 √( ū / nᵢ )
```
**Use it for:** errors per 100 lines of code (varying module sizes), defects per m² (different roll lengths), medication errors per 1,000 doses (varying volume).

{{example:c_u_chart_example}}

::: node laney_p_prime_chart
name: Laney p′ / u′ Charts (Overdispersion)
type: Chart
summary: Modified p and u charts (Laney, 2002) that widen the binomial or Poisson limits by the observed between-subgroup variation (σ_z). They avoid the flood of false alarms that standard attribute charts give when subgroup sizes are very large and the data are overdispersed.
aliases: Laney p prime, Laney u prime, p' chart, overdispersion chart
part_of: topic_attribute_charts
extends: p_chart, u_chart
phase: Measure, Control
:::
```formula
zᵢ = (pᵢ − p̄)/σ_pᵢ,  σ_pᵢ = √(p̄(1 − p̄)/nᵢ);   σ_z = MR̄(z)/1.128
Limits: p̄ ± 3 · σ_pᵢ · σ_z
```
### Why it is needed
With subgroups of tens of thousands (for example website conversions per day, hospital admissions), the binomial σ becomes tiny, and normal day-to-day variation in the true p puts most points "out of control". Laney's method combines the within-subgroup (binomial) variation with the observed between-subgroup variation, much as an I-MR chart would.

- σ_z ≈ 1: no overdispersion, the same as a p chart.
- σ_z > 1: the limits widen accordingly.

::: node g_chart
name: g Chart & t Chart (Rare Events)
type: Chart
summary: Control charts for infrequent events. The g chart plots the number of opportunities (cases, days, units) between successive events (geometric distribution); the t chart plots the time between events. Long intervals are good, and a short interval signals an increased event rate.
aliases: g chart, t chart, rare event chart, time between events, geometric chart
part_of: topic_attribute_charts
is_a: control_chart
uses: geometric_distribution, exponential_distribution
related: c_chart
phase: Measure, Control
:::
```formula
g chart (geometric counts between events):   CL = ḡ,   UCL ≈ ḡ + 3√( ḡ(ḡ + 1) ),   LCL = 0 (approx.)
```
**Why not a c or p chart?** With rare events (infections, serious injuries, catastrophic failures), most periods have zero counts, and c or p charts become useless.

**Example:** surgeries between surgical-site infections: 58, 112, 240, 96, 31, … A run of long intervals (above the centre line) suggests improvement. A very short interval (a point near zero) warrants investigation.

The **t chart** uses times between events, often transformed (for example raised to the 1/3.6 power, to approximate normality for exponential data) and plotted on an I-MR chart.

<!-- ======================================================= ADVANCED CHARTS -->
::: node ewma_chart
name: EWMA Chart (Exponentially Weighted Moving Average)
type: Chart
summary: A control chart that plots an exponentially weighted moving average of the observations, zₜ = λxₜ + (1 − λ)zₜ₋₁. It accumulates information over time, so it detects small sustained shifts (about 0.5–2σ) much faster than Shewhart charts, and is fairly robust to non-normality.
aliases: EWMA, exponentially weighted moving average chart
part_of: topic_advanced_charts
is_a: control_chart
alternative_to: cusum_chart, imr_chart
related: average_run_length, moving_average_chart
bok: IASSC 5.2
requires: control_chart, average_run_length
phase: Measure, Control
:::
```formula
zₜ = λ xₜ + (1 − λ) zₜ₋₁,   z₀ = μ₀
Limits: μ₀ ± L σ √( λ/(2 − λ) · [1 − (1 − λ)^(2t)] )      typical λ = 0.05–0.3, L ≈ 2.7–3
```
**Choosing λ:** a small λ (0.05–0.1) means long memory and good sensitivity to very small shifts. λ = 1 gives the individuals chart.

**Use it when:** you need to detect small drifts (chemical processes, fill weights, environmental monitoring), or as a forecast-based adjustment signal. It is weaker than Shewhart charts for very large sudden shifts, so the two are often used together.

{{example:ewma_cusum}}

::: node cusum_chart
name: CUSUM Chart (Cumulative Sum)
type: Chart
summary: A control chart that accumulates deviations from target, Cₜ⁺ = max(0, xₜ − (μ₀ + K) + Cₜ₋₁⁺) and Cₜ⁻ = max(0, (μ₀ − K) − xₜ + Cₜ₋₁⁻), and signals when either sum exceeds a decision interval H. It is very efficient for detecting small persistent shifts.
aliases: CUSUM, cumulative sum chart, tabular CUSUM, V-mask
part_of: topic_advanced_charts
is_a: control_chart
alternative_to: ewma_chart
related: average_run_length
requires: control_chart, average_run_length
phase: Measure, Control
:::
```formula
K = k σ (k ≈ δ/2, e.g. 0.5 for a 1σ shift)      H = h σ (h ≈ 4–5)
Signal when Cₜ⁺ > H or Cₜ⁻ > H;  the estimated new mean ≈ μ₀ ± (K + Cₜ/Nₜ)
```
Introduced by E. S. Page (1954). The tabular form is standard today; the older graphical **V-mask** is equivalent. With k = 0.5 and h = 5, the CUSUM detects a 1σ shift in about **10 observations** on average, versus about 44 for an individuals chart, while keeping a similar false-alarm rate. See the computed comparison in [[ewma_chart]].

::: node moving_average_chart
name: Moving Average Chart
type: Chart
summary: A control chart that plots the unweighted average of the most recent w observations, with limits μ ± 3σ/√w. It smooths noise to show small shifts, but its points are correlated and the most recent change is diluted.
aliases: MA chart, moving average control chart
part_of: topic_advanced_charts
is_a: control_chart
alternative_to: ewma_chart
phase: Measure, Control
:::
Each plotted point averages w values (for example w = 5), so consecutive points share data and run rules do not apply in the usual way. EWMA is generally preferred, because it weights recent data more and has a cleaner theory.

::: node short_run_spc
name: Short-Run SPC (DNOM, Z-MR Charts)
type: Chart
summary: Techniques for applying SPC when production runs are short and many different part numbers share a process: plotting deviations from nominal (DNOM) or standardized values (Z = (x − target)/σ) so that different parts can share one chart.
aliases: Short run SPC, DNOM chart, deviation from nominal, Z-MR chart, standardized chart
part_of: topic_advanced_charts
is_a: control_chart
related: imr_chart, xbar_r_chart
phase: Measure, Control
:::
| Method | Plot | Assumption |
|---|---|---|
| **DNOM** (deviation from nominal) | x − nominal of each part | All parts have similar σ |
| **Standardized (Z-MR)** | Z = (x − target_part)/σ_part | σ known for each part (or each part family) |
| **Standardized X̄-R** | Standardized subgroup statistics | Same, for subgrouped data |

**Example:** a CNC lathe makes 30 different shafts, each in runs of 20–50 pieces. Plotting the deviation from nominal for every part on one chart shows **machine** behaviour (drift, setup errors) across all runs, which part-by-part charts with only 20 points each could never show.

::: node three_way_chart
name: Three-Way Chart (I-MR-R/S)
type: Chart
summary: A set of three charts for processes in which within-subgroup variation does not represent the between-subgroup common-cause variation (for example batch processes, or several positions on one part): an individuals chart and a moving-range chart of the subgroup means, plus a range or standard deviation chart of the within-subgroup variation.
aliases: I-MR-R, I-MR-S, between/within chart, three way control chart
part_of: topic_advanced_charts
is_a: control_chart
related: rational_subgrouping, families_of_variation, xbar_r_chart
phase: Measure, Control
:::
**Problem it solves:** if you measure 5 positions on each sheet, the within-sheet variation is small, and X̄-chart limits based on it are far too tight for the natural sheet-to-sheet variation. Every point then appears out of control.

**Solution:**
- **Chart 1:** subgroup means on an I chart with limits from the moving range of the means (between variation).
- **Chart 2:** the MR chart of the means.
- **Chart 3:** an R or S chart of the within-subgroup variation.

Each family of variation is monitored against its own appropriate limits.

::: node hotelling_t2_chart
name: Hotelling T² Chart (Multivariate SPC)
type: Chart
summary: A multivariate control chart that combines several correlated quality characteristics into one statistic, T² = (x − x̄)ᵀS⁻¹(x − x̄), accounting for their correlation. It detects unusual combinations that separate univariate charts would miss.
aliases: T-squared chart, multivariate control chart, Hotelling's T2
part_of: topic_advanced_charts
is_a: control_chart
uses: bivariate_normal_distribution
related: principal_component_analysis, multivariate_analysis
phase: Measure, Control
:::
**Why it is needed:** suppose length and width of a stamped part are strongly positively correlated. A part that is long but narrow can be within both univariate limits yet very unusual jointly. T² flags it, because it lies outside the correlation ellipse.

**Practice:** compute the limits from F- or χ²-based formulas (Phase I vs Phase II differ). When T² signals, **decompose** it (for example the MYT decomposition) or look at the variable contributions to find which variables caused the signal. For many variables (dozens of sensors), use PCA-based charts (T² on the principal components plus SPE / Q residual charts).

::: node pre_control
name: Pre-Control
type: Tool
summary: A simple shop-floor technique based on specification limits. The tolerance is divided into green (the middle half), yellow (the outer quarters) and red (outside the specifications) zones, and decision rules on pairs of consecutive parts tell the operator when to run, adjust or stop. It is suitable only for capable processes.
aliases: Pre-control, stoplight control, rainbow chart, PC
part_of: topic_advanced_charts
alternative_to: xbar_r_chart
developed_by: person_shainin
related: specification_limits, control_vs_spec_limits
phase: Control
:::
### Rules (classic version)
1. **Setup qualification:** run until **5 consecutive parts are green**.
2. **Running:** periodically sample **2 consecutive parts**:
   - both green, or one green and one yellow → continue;
   - two yellows on the same side → adjust (the process has shifted);
   - two yellows on opposite sides → stop and investigate (the variation increased);
   - any red → stop, adjust, re-qualify.
3. **Frequency:** aim for about 6 sample pairs between typical adjustments.

**History:** developed in the 1950s by consultants at Rath & Strong; Dorian Shainin promoted it.

**Pros:** simple, no calculations, immediate decisions, small samples.
**Cons:** based on specifications, not process behaviour; gives no information about stability or about special causes inside the green zone; inappropriate for processes with low capability (Cpk < about 1.1). Statisticians debate it. Use it for capable processes with simple setup-drift behaviour.

<!-- ========================================================= CONTROL PLANS -->
::: node control_plan
name: Control Plan
type: Tool
summary: The document that specifies how a process will be kept in control after improvement. For each process step and critical characteristic (product or process) it lists the specification, measurement method, sample size and frequency, control method, reaction plan and owner. It is the main Control-phase deliverable.
aliases: Control plan, process control plan, AIAG control plan
part_of: topic_control_plans
phase: Control
uses: pfmea, statistical_process_control, poka_yoke, response_plan
related: process_owner_handoff, measurement_system_reanalysis, standard_work
bok: ASQ CSSBB VIII.C.2 · IASSC 5.3
requires: fmea, statistical_process_control, measurement_system_analysis
:::
### Typical columns (AIAG style, simplified)
| Process step | Characteristic (product / process) | Special class | Specification | Measurement method | Sample size & frequency | Control method | Reaction plan | Owner |
|---|---|---|---|---|---|---|---|---|
| 30 Turning | Shaft Ø 25.00 ± 0.05 (product) | CC | 24.95–25.05 | Air gauge (GR&R 8%) | 5 pcs/hour | X̄-R chart | OCAP-30; quarantine since last good subgroup | Operator / shift lead |
| 30 Turning | Spindle coolant temperature (process) | SC | 20 ± 2 °C | Thermocouple → PLC | Continuous | Alarm + interlock | Stop at alarm; maintenance call | PLC / maintenance |
| 40 Deburr | Burr present | – | None allowed | Fixture go/no-go | 100% | Poka-yoke fixture | Reject & rework; check tool | Operator |
| 60 Pack | Correct label | – | Matches order | Barcode scan | 100% | Scan-to-print interlock | Line stops on mismatch | Packer |

### Principles
- Every high-risk cause in the [[pfmea|PFMEA]] needs a control in the control plan, and vice versa.
- Prefer controls at the top of the hierarchy (design out → poka-yoke → automated SPC → visual → inspection → training).
- Control the **Xs** (prevention), not just the Ys (detection).
- Include the measurement system and its MSA status, and a reaction plan for **every** row.
- AIAG distinguishes **prototype**, **pre-launch** and **production** control plans.

**Transactional example:** "Invoice field accuracy: 100% PO match check by the system (poka-yoke); weekly p chart of first-pass invoice accuracy; reaction: root-cause any week above the UCL; owner: AR supervisor."

::: node response_plan
name: Response (Reaction) Plan
type: Tool
summary: The documented actions to take when a monitored characteristic signals out of control or out of specification: who acts, how to contain affected output, how to diagnose and correct, when to escalate, and how to record it. It is part of the control plan.
aliases: Reaction plan, response plan, escalation plan
part_of: topic_control_plans
phase: Control
related: ocap, control_plan
bok: IASSC 5.3
:::
### Elements
1. **Trigger:** the specific signal (control-chart rule, specification violation, alarm, KPI threshold).
2. **Immediate response:** stop or continue? Contain (quarantine, hold shipments, notify the customer if needed).
3. **Diagnosis:** a checklist of likely causes ([[ocap|OCAP]]).
4. **Correction and verification:** confirm the return to control.
5. **Escalation:** who is notified, and when (time-based and severity-based).
6. **Documentation:** the log, and feedback into the FMEA and control plan.

**Example (service KPI):** if the call-abandon rate exceeds the UCL on the daily p chart, the team lead checks staffing against the forecast within 1 hour, activates on-call agents if understaffed, and logs the cause. Two signals in a week escalate to the operations manager for a root-cause review.

::: node process_documentation
name: Process Documentation & Document Control
type: Concept
summary: Keeping the improved process documented and current (SOPs, work instructions, visual aids, process maps, control plans, training records) under document control: approval, versioning, distribution, availability at the point of use, and periodic review.
aliases: Documentation, SOP, document control, documented information
part_of: topic_control_plans
phase: Control
related: work_instructions, standard_work, iso_9001, control_plan
bok: ASQ CSSBB VIII.D.3
:::
### Documentation checklist at project close
Updated SOPs and work instructions · revised process maps · the control plan · updated FMEA · standard work sheets · training materials and records · visual standards (photos of the correct state) · gage instructions and MSA records · the project storyboard and final report.

### Document control essentials
Unique ID and revision · reviewed and approved by authorized people · obsolete versions removed from use · available where the work is done · change history · periodic review dates. These are core [[iso_9001|ISO 9001]] requirements for "documented information".

::: node layered_process_audits
name: Layered Process Audits (LPA)
type: Tool
summary: Short, frequent audits of critical process steps and standards performed by several layers of the organization (team leaders daily, supervisors weekly, managers monthly). They verify adherence to standards and controls and catch drift early, which sustains improvements and builds leadership engagement.
aliases: LPA, layered audits, CQI-8
part_of: topic_control_plans
phase: Control
related: leader_standard_work, sustaining_improvements, control_plan
:::
### Design
- **Checklist** of 10–20 yes/no questions focused on high-risk items: the control plan, PFMEA high-AP items, poka-yoke verification, standard work, 5S, recent customer complaints.
- **Layers and frequency:** team leader every shift or day; supervisor weekly; plant manager monthly. Higher layers check fewer items, but their presence matters.
- **Rotation:** auditors audit different areas and question sets.
- **Response:** a "no" is fixed on the spot if possible, otherwise logged with an owner. Trends are reviewed monthly.

The automotive industry formalized LPAs (AIAG's CQI-8 guideline). Some OEMs require them from suppliers.

::: node measurement_system_reanalysis
name: Measurement System Re-Analysis
type: Tool
summary: Re-verifying the adequacy of measurement systems in the Control phase and periodically afterwards, after process or gage changes, for new gages or operators, and per the control plan schedule, so that monitoring data stay trustworthy.
aliases: MSA reanalysis, periodic MSA, gage re-verification
part_of: topic_control_plans
phase: Control
uses: gage_rr, attribute_agreement_analysis, calibration
related: measurement_system_analysis, control_plan
bok: ASQ CSSBB VIII.C.1
:::
**Triggers:** a new or repaired gage; new appraisers; a changed measurement method or fixture; a process improvement that has **narrowed** the process variation (a gage that was fine for the old spread may be inadequate for the new, tighter spread: its %Study Var rises); periodic schedules (for example annual GR&R for CC characteristics); suspicious control-chart behaviour.

**Tip:** the narrowing effect is frequently overlooked. After a successful variation-reduction project, re-run the GR&R with %Study Var computed on the **new** process variation.

::: node process_owner_handoff
name: Process Owner Handoff (Transition)
type: Tool
summary: The formal transfer of the improved process from the project team to the process owner: training, an accepted control plan and response plan, documentation, monitoring responsibilities, open actions, and agreed follow-up checkpoints, confirmed by signature at the Control tollgate.
aliases: Handoff, handover, transition plan, project transition
part_of: topic_control_plans
phase: Control
related: process_owner, control_plan, project_closure, raci_matrix
bok: IASSC 5.3
:::
### Handoff checklist
- [ ] Process owner trained on the new process, the control charts and the OCAP.
- [ ] Control plan and response plan reviewed and **signed** by the process owner.
- [ ] Documentation updated and released (SOPs, work instructions, training records).
- [ ] Monitoring responsibilities assigned ([[raci_matrix|RACI]]), and data collection running.
- [ ] Open action items listed with owners and dates.
- [ ] Follow-up reviews scheduled (for example at 30, 60, 90 days and 6 and 12 months).
- [ ] Benefits tracking agreed with Finance.
- [ ] Sponsor sign-off at the Control tollgate.

<!-- ============================================================== SUSTAIN -->
::: node sustaining_improvements
name: Sustaining Improvements
type: Concept
summary: The mechanisms that keep gains from eroding after a project ends: standardized and mistake-proofed processes, visual management, SPC with response plans, leader standard work and audits, aligned metrics and incentives, process ownership, training, and integration into the management system.
aliases: Sustain, sustainment, holding the gains, sustainability of improvements
part_of: topic_sustain
phase: Control
uses: standard_work, poka_yoke, statistical_process_control, leader_standard_work, layered_process_audits
related: control_plan, ongoing_evaluation, lewin_change_model
bok: ASQ CSSBB VIII.D
:::
### Why gains erode
The team disbands and attention moves elsewhere · the old habits and systems remain (IT, metrics, incentives) · new people arrive without training · no one monitors the data · controls rely on memory and goodwill · the process owner was never really engaged.

### Sustainment toolkit (strongest first)
1. Design or mistake-proof the new method in ([[poka_yoke]]).
2. Change the systems: IT defaults, forms, layouts, metrics and incentives.
3. Standard work and visual management.
4. SPC on the critical Xs and Ys, with OCAPs.
5. Leader standard work, tiered huddles, [[layered_process_audits|layered audits]].
6. Training, with refreshers and onboarding.
7. Periodic reviews: 30, 60, 90 days, 6 and 12 months ([[ongoing_evaluation]]).

**Measure sustainment:** show the control chart 6–12 months after closure, which is the most convincing evidence a project has.

::: node lessons_learned
name: Lessons Learned
type: Tool
summary: Systematically capturing what went well, what did not and why (technical findings, methodological insights, team and stakeholder lessons) at the end of each phase and project, then storing and sharing them so future projects can benefit.
aliases: Lessons learned, after action review, AAR, retrospective, post-mortem
part_of: topic_sustain
phase: Control
related: hansei, project_closure, solution_replication, yokoten
bok: ASQ CSSBB VIII.D.1
:::
### After-action review format (US Army origin, widely used)
1. What was supposed to happen?
2. What actually happened?
3. Why was there a difference?
4. What will we sustain, and what will we improve next time?

**Make it useful:** be specific ("the baseline data extract took 6 weeks because no one in IT was on the team. Add IT to the charter for data-heavy projects"), store it in a searchable project repository, review lessons at the start of new projects, and feed recurring lessons into the deployment's training and standards.

::: node solution_replication
name: Replication (Horizontal Deployment)
type: Tool
summary: Spreading a proven solution to other lines, sites, products or processes with similar problems, often multiplying a project's benefits at low additional cost. Opportunities are identified at closure, owned by the relevant process owners and tracked.
aliases: Replication, horizontal deployment, copy and adapt, best practice transfer
part_of: topic_sustain
phase: Control
uses: yokoten
related: case_intel_copy_exactly, lessons_learned, project_closure
:::
### Replication plan
- List the candidate areas (similar process, equipment, product, failure mode).
- For each, an owner and a plan to adapt: verify that the root cause also applies there ([[genchi_genbutsu|go and see]]); do not copy blindly.
- Estimate the incremental benefit; track it as a separate, smaller project or kaizen.

**Real-world extreme:** Intel's **Copy Exactly!** methodology replicates proven semiconductor processes identically across fabs, down to equipment and procedures, so that a new fab matches the yield of the development fab quickly ([[case_intel_copy_exactly]]).

::: node ongoing_evaluation
name: Ongoing Evaluation
type: Concept
summary: Continuing to review the performance and capability of the improved process after project closure, through control-chart reviews, periodic capability studies, audits and management review. Controls stay effective, and new improvement opportunities are identified.
aliases: Ongoing evaluation, periodic review, continual improvement review
part_of: topic_sustain
phase: Control
related: sustaining_improvements, management_review, project_identification
bok: ASQ CSSBB VIII.D.4
:::
**Mechanisms:** tiered KPI reviews (daily, weekly, monthly); quarterly capability re-studies of the CTQs; control-plan effectiveness reviews (are the reaction plans used? are signals declining?); audits; customer feedback; benchmarking updates.

**The loop:** when evaluation shows a stable but insufficient process, or a new gap, it becomes the next project ([[project_identification]]). That is how continual improvement (PDCA at the organizational level) works.

::: node management_review
name: Management Review
type: Term
summary: A periodic, top-management review of the performance and effectiveness of the quality management system and improvement programmes (objectives, KPIs, audits, customer feedback, risks, improvement opportunities), as required by ISO 9001.
aliases: Management review, QMS review
part_of: topic_sustain
related: iso_9001, ongoing_evaluation, lss_steering_committee
:::
In a Lean Six Sigma deployment, the steering committee's portfolio and results review often feeds, or forms part of, the formal management review.

::: node project_closure
name: Project Closure
type: Tool
summary: Formally ending a project once goals are verified and sustained, the process owner has accepted the controls, benefits are validated by Finance, documentation and lessons learned are archived, replication opportunities are logged, and the team is recognized.
aliases: Closing the project, project close-out, final report, storyboard
part_of: topic_sustain
phase: Control
uses: lessons_learned, benefits_validation, process_owner_handoff
related: tollgate_review, solution_replication, team_performance_evaluation
bok: ASQ CSSBB VIII.D
:::
### Closure checklist
- [ ] Goal achieved and verified statistically (before/after test; control chart stable in the new state).
- [ ] Control plan in place and owned; handoff signed.
- [ ] Financial benefits validated by Finance; tracking set up.
- [ ] Documentation and storyboard archived in the project database.
- [ ] Lessons learned captured and shared.
- [ ] Replication opportunities identified and assigned.
- [ ] Team recognized and celebrated.
- [ ] Sponsor signs closure at the Control tollgate.

**Projects that do not meet the goal** are also closed formally, with their learning documented. The most common reasons are a wrong scope, an unverified cause, or a lack of control.

<!-- ======================================================= ACCEPTANCE SAMPLING -->
::: node acceptance_sampling
name: Acceptance Sampling
type: Methodology
summary: Deciding whether to accept or reject a lot by inspecting a random sample and comparing the number of defectives (attributes plans) or the sample statistics (variables plans) with acceptance criteria. Its statistical risks are characterized by the operating characteristic curve.
aliases: Lot acceptance sampling, sampling inspection, LASP
part_of: topic_acceptance_sampling
uses: oc_curve, sampling_plans, binomial_distribution, hypergeometric_distribution
related: producers_consumers_risk, ansi_asq_z14, appraisal_costs
developed_by: org_bell_labs
:::
### When it is appropriate
Destructive testing; large volumes where 100% inspection is costly or error-prone (inspection fatigue); supplier lots without process data; contractual requirements.

### Limitations
- It does **not** improve quality: it only sorts lots, with risk.
- It accepts some bad lots and rejects some good lots.
- Deming criticized routine acceptance sampling. He argued that, under stable conditions, the economical choice is usually either **no inspection or 100% inspection**, depending on the ratio of inspection cost to the cost of a defect escaping (his "all-or-none" rule).

**The modern approach:** require **process control and capability evidence** from suppliers (SPC, Cpk, PPAP). Use sampling as a transitional or audit tool, and move toward skip-lot or dock-to-stock as confidence grows.

Dodge and Romig developed many classic sampling plans at Bell Telephone Laboratories in the 1920s–40s.

::: node oc_curve
name: Operating Characteristic (OC) Curve
type: Chart
summary: The curve showing a sampling plan's probability of accepting a lot (Pa) as a function of the lot's true fraction defective. It shows the plan's discrimination, its producer's risk at the AQL and its consumer's risk at the LTPD.
aliases: OC curve, operating characteristic curve
part_of: topic_acceptance_sampling
uses: binomial_distribution
related: producers_consumers_risk, aql, ltpd, sampling_plans
phase: Control
:::
```formula
Single plan (n, c):  Pa(p) = Σ_{d=0..c} C(n, d) pᵈ (1 − p)ⁿ⁻ᵈ       (binomial; hypergeometric for small lots)
```
**Reading it:** the ideal OC curve is a vertical step (accept every good lot, reject every bad one), which only 100% perfect inspection achieves. Larger n makes the curve steeper (more discriminating). Larger c shifts it to the right (more lenient).

{{example:oc_curve_example}}

::: node aql
name: Acceptable Quality Level (AQL)
type: Metric
summary: In acceptance sampling standards, the quality level (percent defective or defects per hundred units) that is the worst tolerable process average for lots to be routinely accepted. Plans are designed so that lots at the AQL are accepted most of the time (typically about 95%).
aliases: AQL, acceptable quality limit
part_of: topic_acceptance_sampling
related: ltpd, producers_consumers_risk, ansi_asq_z14, oc_curve
phase: Control
:::
**Common misunderstanding:** an AQL of 1.0% is **not** a target or a permission to ship 1% defective. It is a parameter of the sampling scheme. Lots that are worse than the AQL can still be accepted, sometimes with high probability. Customers increasingly specify **zero-defect (c = 0) plans** and capability requirements instead.

The producer's risk α is associated with the AQL: Pa(AQL) ≈ 1 − α.

::: node ltpd
name: LTPD / RQL (Lot Tolerance Percent Defective)
type: Metric
summary: The lot quality level considered unacceptable (the rejectable quality level), at which a sampling plan should have a low probability of acceptance equal to the consumer's risk β (often 10%).
aliases: LTPD, RQL, rejectable quality level, lot tolerance percent defective, LQ
part_of: topic_acceptance_sampling
related: aql, producers_consumers_risk, oc_curve
phase: Control
:::
**Example:** with the plan n = 50, c = 1, Pa(p = 7.6%) ≈ 0.10. The LTPD at β = 10% is therefore about **7.6%**. Lots that bad are still accepted 1 time in 10.

Consumers designing plans start from the LTPD they must protect against. The Dodge-Romig LTPD tables are designed this way.

::: node producers_consumers_risk
name: Producer's Risk (α) & Consumer's Risk (β)
type: Concept
summary: In acceptance sampling, the producer's risk α is the probability of rejecting a lot of acceptable quality (at the AQL), and the consumer's risk β is the probability of accepting a lot of unacceptable quality (at the LTPD). They are the sampling counterparts of Type I and Type II errors.
aliases: Producer risk, consumer risk, alpha beta risk sampling
part_of: topic_acceptance_sampling
related: type_i_error, type_ii_error, aql, ltpd, oc_curve
:::
| Risk | Definition | Typical value | Who bears it |
|---|---|---|---|
| **Producer's risk α** | P(reject \| lot quality = AQL) | 5% | The supplier: good lots are returned |
| **Consumer's risk β** | P(accept \| lot quality = LTPD) | 10% | The customer: bad lots get through |

A plan is designed by choosing (n, c) so that its OC curve passes through the two points (AQL, 1 − α) and (LTPD, β). Measurement error ([[measurement_error_impact]]) adds further misclassification risk on top of the sampling risk.

::: node sampling_plans
name: Sampling Plan Types
type: Concept
summary: The forms of acceptance sampling plans: single (n, c), double, multiple and sequential plans for attributes; variables plans based on sample means and standard deviations; c = 0 plans; skip-lot and continuous sampling plans; and switching rules between normal, tightened and reduced inspection.
aliases: Single sampling, double sampling, sequential sampling, variables sampling, c=0 plans, skip lot, CSP-1
part_of: topic_acceptance_sampling
related: acceptance_sampling, ansi_asq_z14, oc_curve
:::
| Plan | Mechanism | Pros / cons |
|---|---|---|
| **Single** (n, c) | Inspect n; accept if defectives ≤ c | Simple; fixed sample size |
| **Double** | Inspect n₁; accept, reject, or take a second sample n₂ | Smaller average sample; more complex |
| **Multiple / sequential** | Several small samples, or item-by-item (Wald's SPRT) | Smallest average sample; complex administration |
| **Variables** (ANSI/ASQ Z1.9) | Use x̄ and s against the specifications | Much smaller n for the same protection; assumes normality, one characteristic at a time |
| **c = 0** (zero acceptance number) | Accept only if no defectives are found | Aligns with zero-defect expectations; more lots rejected at low defect levels |
| **Skip-lot** | Inspect only a fraction of lots after a good history | Rewards good suppliers |
| **Continuous** (Dodge CSP-1) | 100% inspection until i consecutive good units, then a fraction f | For continuous production flows |

**Switching rules** (in Z1.4): move to tightened inspection after poor results, and to reduced inspection after a sustained good history. These are essential to the protection the scheme offers.

::: node ansi_asq_z14
name: ANSI/ASQ Z1.4 & Z1.9 (ISO 2859 / 3951)
type: Standard
summary: The widely used sampling standards. Z1.4 covers attribute inspection (derived from MIL-STD-105E, equivalent to ISO 2859-1); Z1.9 covers variables inspection (from MIL-STD-414, akin to ISO 3951). Sample sizes come from the lot size, the inspection level and the AQL, with switching rules.
aliases: Z1.4, Z1.9, MIL-STD-105, ISO 2859-1, ISO 3951, sampling tables
part_of: topic_acceptance_sampling
related: aql, sampling_plans, acceptance_sampling
:::
### Using Z1.4 (single sampling, normal inspection)
1. Lot size → table → **sample size code letter** (at general inspection level II, the default; levels I and III, and special levels S-1 to S-4, also exist).
2. Code letter + AQL → table → **sample size n, acceptance number Ac, rejection number Re**.

**Example:** lot size 2,000 at level II gives code letter **K** (n = 125). With AQL 1.0%: **Ac = 3, Re = 4**. Accept the lot if ≤ 3 defectives are found in 125.

MIL-STD-105E was cancelled by the US Department of Defense in 1995 in favour of commercial standards such as Z1.4.

::: node aoq_aoql
name: AOQ & AOQL (Average Outgoing Quality)
type: Metric
summary: For rectifying inspection (rejected lots are 100% screened and defectives replaced), the average outgoing quality AOQ is the expected defect level shipped as a function of the incoming quality. The AOQL is its maximum, the worst average quality the plan can let through in the long run.
aliases: AOQ, AOQL, average outgoing quality limit, rectifying inspection
part_of: topic_acceptance_sampling
uses: oc_curve
related: acceptance_sampling
phase: Control
:::
```formula
AOQ(p) ≈ p · Pa(p) · (N − n) / N        AOQL = max over p of AOQ(p)
```
**Intuition:** at very good incoming quality, AOQ is low because there are few defects. At very bad incoming quality, AOQ is also low, because most lots are rejected and screened. In between, AOQ peaks: that peak is the AOQL. The Dodge-Romig AOQL tables design plans to guarantee a maximum AOQL while minimizing total inspection. See the AOQ curve in [[oc_curve]].
