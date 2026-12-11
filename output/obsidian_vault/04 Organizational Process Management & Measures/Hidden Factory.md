---
id: hidden_factory
type: Concept
domain: "Organizational Process Management & Measures"
aliases: ["Hidden plant", "rework loops", "invisible factory"]
tags: [lssbb/Concept, domain/business_measures]
---
# Hidden Factory

> The unseen, unplanned work (rework loops, re-inspection, workarounds, expediting) that consumes capacity because work was not done right the first time. It is revealed by comparing first-pass yield or rolled throughput yield with final yield.

### Why it is hidden
Traditional **final yield** counts only units scrapped at the end. Units that were reworked and eventually passed look "good", so the rework capacity, time and cost are invisible in the yield metric.

### Example
A 4-step process ships 98% good units (final yield). But step yields first time through are 92%, 95%, 90% and 96%:

- RTY = 0.92 × 0.95 × 0.90 × 0.96 = **0.755**;
- so about **24.5%** of units needed at least one rework loop, the hidden factory;
- a reported yield of 98% hides the fact that about a quarter of the units needed extra work.

See [[Rolled Throughput Yield (RTY)]]. Feigenbaum estimated the "hidden plant" at 15–40% of capacity in typical plants of his time.

### Why it matters for Lean
Rework loops add WIP and variation, so lead time increases ([[Little's Law]]). Eliminating the hidden factory frees capacity without capital investment.

## Relationships

- **is part of**: [[Cost of Quality]]
- **was developed / popularized by**: [[Armand V. Feigenbaum]]
- **is related to**: [[Cost of Poor Quality (COPQ)]], [[Cost of Quality (COQ)]], [[Feigenbaum's Total Quality Control]], [[First Pass Yield (FPY)]], [[Internal Failure Costs]], [[Rolled Throughput Yield (RTY)]], [[Waste of Defects]]
