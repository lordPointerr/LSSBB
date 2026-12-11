---
id: discrete_event_simulation
type: Tool
domain: "Improve Phase"
aliases: ["DES", "process simulation", "simulation modelling", "SimPy", "Arena"]
tags: [lssbb/Tool, domain/improve, phase/analyze, phase/improve]
bok: "ASQ CSSBB VII.C.2"
---
# Discrete-Event Simulation

> Computer modelling of a process as a sequence of events over time (arrivals, service, queues, resource use) with random variation, to test what-if scenarios (staffing, layout, scheduling, WIP limits) and predict lead times and utilization before changing the real system.

### Steps
1. Define the questions and the KPIs (lead time, queue length, utilization, throughput).
2. Map the process flow and logic (routing, priorities, resources).
3. Collect input data and fit distributions (arrivals: often Poisson/exponential; service times: lognormal or Weibull).
4. Build the model (Arena, Simul8, FlexSim, AnyLogic, or Python SimPy).
5. **Verify** (the model does what you intend) and **validate** (it reproduces the current-state metrics).
6. Run scenarios with multiple replications, and compare them statistically.
7. Recommend, pilot and implement.

**Example:** an emergency department simulation shows that adding a "fast track" for low-acuity patients at peak hours cuts the median waiting time far more than adding a doctor overnight, a change that would have been expensive to discover by trial and error ([[Example Project 3- Reducing Emergency Department Waiting (Healthcare Lean Six Sigma)]]).

## Relationships

- **is part of**: [[Piloting, Simulation & Implementation]]
- **uses**: [[Monte Carlo Simulation]], [[Probability Distributions (Overview)]]
- **is related to**: [[Lean Healthcare]], [[Little's Law]], [[Monte Carlo Simulation]], [[Theory of Constraints (TOC)]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is illustrated by**: [[Example Project 3- Reducing Emergency Department Waiting (Healthcare Lean Six Sigma)]]
