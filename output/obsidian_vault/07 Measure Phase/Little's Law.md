---
id: littles_law
type: Concept
domain: "Measure Phase"
aliases: ["Little's law", "L = λW", "WIP = TH × CT"]
tags: [lssbb/Concept, domain/measure, phase/measure, phase/analyze, phase/improve]
bok: "ASQ CSSBB V.A.1"
---
# Little's Law

> In a stable system, average WIP = average throughput × average lead time (L = λW), so lead time = WIP ÷ throughput. It shows that reducing WIP shortens lead time without anyone working faster.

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


> [!example] Computed worked example: Little's Law verified by simulation, and why high utilization creates queues

> A single-server queue (a call agent or a machine) is simulated with Poisson arrivals at λ = 0.8/min and exponential service at μ = 1.0/min (utilization ρ = 80%), for 120,000 customers (seed 1961). WIP is measured **independently** by sampling the number of customers in the system at 20,000 random times:
>
> | Quantity | Value |
> | :--- | ---: |
> | Average number in system (sampled), L | 4.24 |
> | Arrival (throughput) rate, λ | 0.805 /min |
> | Average time in system, W | 5.24 min |
> | λ × W | 4.22 |
> | Theory for M/M/1: L = ρ/(1 − ρ) | 4.00 |
>
> L ≈ λ·W, as Little's Law requires. To cut the time in system without speeding up service, cut WIP (arrivals released), or reduce variability.
>
> ![[littles_law_example_6.svg]]
> *Lines: queueing theory. Dots: simulation. Halving service-time variability halves the wait at any utilization.*
>
> | Utilization | Wait, random service (sim.) | Wait, constant service (sim.) |
> | ---: | ---: | ---: |
> | 30% | 0.43 | 0.21 |
> | 50% | 0.98 | 0.50 |
> | 70% | 2.34 | 1.15 |
> | 80% | 4.07 | 1.95 |
> | 90% | 9.35 | 4.48 |
> | 95% | 17.53 | 7.96 |
>
> **Lean + Six Sigma in one picture:** lower utilization at the constraint (Lean, TOC) and lower variability (Six Sigma) both shorten queues dramatically.


<!-- ------------------------------------------------- process analysis -->

## Relationships

- **is part of**: [[Process Flow Metrics]]
- **uses**: [[Lead Time]], [[Throughput]], [[Work in Process (WIP)]]
- **is related to**: [[Batch Size Reduction]], [[CONWIP (Constant Work in Process)]], [[Cycle Time]], [[Discrete-Event Simulation]], [[Kanban]], [[Lead Time]], [[Process Cycle Efficiency (PCE)]], [[Push vs Pull Systems]], [[Throughput]], [[Waste of Inventory]], [[Work in Process (WIP)]], [[Work in Queue (WIQ)]]
- **requires (prerequisite)**: [[Lead Time]], [[Throughput]], [[Work in Process (WIP)]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]], [[Measure Phase]]
- **is used by**: [[CONWIP (Constant Work in Process)]]
- **is illustrated by**: [[Example Project 3- Reducing Emergency Department Waiting (Healthcare Lean Six Sigma)]]
