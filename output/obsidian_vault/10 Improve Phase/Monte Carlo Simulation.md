---
id: monte_carlo_simulation
type: Tool
domain: "Improve Phase"
aliases: ["Monte Carlo", "stochastic simulation", "probabilistic simulation"]
tags: [lssbb/Tool, domain/improve, phase/improve]
---
# Monte Carlo Simulation

> Estimating the distribution of an output by repeatedly sampling random values of uncertain inputs from their probability distributions and computing the output many times. It is used for tolerance stack-ups, schedule and cost risk, financial benefits and yield prediction.

### Steps
1. Build the transfer function Y = f(X₁, …, Xₖ) (an equation, a spreadsheet, or a DOE/regression model).
2. Assign each uncertain X a distribution (normal, triangular, uniform, lognormal) and, where needed, correlations.
3. Draw random values and compute Y. Repeat 10,000+ times.
4. Analyze the distribution of Y: mean, percentiles, P(Y > spec), sensitivity (which X drives the variance in Y).

**Uses:** assembly tolerance stack-ups ([[Tolerance Stack-Up (Worst Case vs RSS)]]), project completion probability (instead of [[PERT (Program Evaluation and Review Technique)|PERT]]'s single critical path), NPV risk ([[Cost-Benefit Analysis]]), predicted capability of a new process ([[Design for Six Sigma (DFSS)|DFSS]]).


> [!example] Computed worked example: Monte Carlo simulation of order lead time

> Five sequential steps, each with a triangular duration (min, most likely, max) in days estimated by the team. 20,000 simulated orders (seed 1946).
>
> | Step | Min / mode / max (days) | Mean | Rank correlation with total |
> | :--- | :--- | ---: | ---: |
> | Order entry | 0.1 / 0.25 / 1.0 | 0.45 | 0.19 |
> | Credit check | 0.0 / 0.5 / 3.0 | 1.16 | 0.66 |
> | Picking | 0.2 / 0.5 / 1.5 | 0.73 | 0.27 |
> | Packing | 0.1 / 0.2 / 0.5 | 0.27 | 0.08 |
> | Shipping | 1.0 / 2.0 / 4.0 | 2.34 | 0.64 |
>
> | Scenario | Mean | Median | 90th percentile | P(lead time > 5 days) |
> | :--- | ---: | ---: | ---: | ---: |
> | Current process | 4.94 | 4.90 | 6.25 | 45.8% |
> | Automated credit check | 3.91 | 3.87 | 4.88 | 7.6% |
>
> **Insights:** the sensitivity column shows that **shipping and credit check** drive most of the lead-time variation. Automating the credit check cuts the share of orders over 5 days dramatically. A single-point estimate (adding the modes = 3.45 days) would have badly understated the risk of late orders.
>
> ![[monte_carlo_leadtime_43.svg]]


## Relationships

- **is part of**: [[Piloting, Simulation & Implementation]]
- **uses**: [[Probability Distributions (Overview)]], [[Uniform Distribution]]
- **is related to**: [[Cost-Benefit Analysis]], [[Discrete-Event Simulation]], [[PERT (Program Evaluation and Review Technique)]], [[Tolerance Stack-Up (Worst Case vs RSS)]], [[Uniform Distribution]]
- **requires (prerequisite)**: [[Probability Distributions (Overview)]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[DFSS Design Scorecard]], [[Discrete-Event Simulation]], [[Tolerance Stack-Up (Worst Case vs RSS)]]
