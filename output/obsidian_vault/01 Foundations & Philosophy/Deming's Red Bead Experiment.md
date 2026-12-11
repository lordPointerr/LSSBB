---
id: red_bead_experiment
type: Concept
domain: "Foundations & Philosophy"
aliases: ["Red bead experiment", "red beads"]
tags: [lssbb/Concept, domain/foundations]
---
# Deming's Red Bead Experiment

> Deming's classroom demonstration in which "willing workers" scoop beads (about 20% red = defects) with a paddle. Defect counts vary by chance alone, which shows that rewarding, punishing or ranking workers for results produced by the system is futile.

### How it runs
- A box holds white beads mixed with about 20% red beads (the "defects" that come with the supplier's material).
- Six "willing workers" each dip a paddle with 50 holes into the box once a day for several "days". Inspectors count the red beads, and a recorder posts the results.
- Management uses slogans ("zero defects!"), merit pay, warnings and firings: the best workers are praised, the worst are put on probation, and eventually the "worst" are fired.

### What it shows
- Counts vary between about 3 and 17 red beads per paddle. This is pure **binomial** variation with n = 50 and p ≈ 0.2: mean 10, σ = √(50 × 0.2 × 0.8) ≈ 2.8, and 3σ limits ≈ 1.5 to 18.5.
- Every result is inside the control limits, so worker differences are random. The "best" worker this week is not the best next week.
- The only way to reduce red beads is to **change the system**: the supplier's mix, the method, the tools. That is management's job.

### Lessons for Black Belts
- Ranking people on outputs driven by common causes is unfair and destructive (see Deming's points 8, 10, 11 and 12 in [[Deming's 14 Points for Management]]).
- Put the data on a [[Control Chart]] before praising or blaming anyone.


> [!example] Computed worked example: Red bead experiment: 6 willing workers, 4 days

> Each worker scoops 50 beads per day from a box with 20% red beads (binomial simulation, seed 1982). Red beads found:
>
> | Worker | Day 1 | Day 2 | Day 3 | Day 4 | Total |
> | :--- | ---: | ---: | ---: | ---: | ---: |
> | Ann | 13 | 12 | 7 | 12 | 44 |
> | Bob | 6 | 10 | 6 | 12 | 34 |
> | Chen | 11 | 15 | 11 | 9 | 46 |
> | Dee | 6 | 10 | 7 | 16 | 39 |
> | Eva | 5 | 3 | 10 | 8 | 26 |
> | Femi | 9 | 8 | 9 | 6 | 32 |
>
> np̄ = 9.21 red beads; σ = √(n·p̄·(1 − p̄)) = 2.74; **UCL = 17.4**, LCL = 1.0. All 24 results lie inside the limits. The 'best worker' was **Eva** on day 1 and **Femi** on day 4: rankings are random. Rewarding or punishing workers here would be pure noise-chasing.
>
> ![[red_bead_sim_2.svg]]


## Relationships

- **is part of**: [[Variation & Process Thinking]]
- **illustrates**: [[Binomial Distribution]], [[Common Cause Variation]], [[System of Profound Knowledge]]
- **was developed / popularized by**: [[W. Edwards Deming]]
- **is related to**: [[Binomial Distribution]], [[Deming's 14 Points for Management]]
