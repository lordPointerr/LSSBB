---
id: wiq
type: Metric
domain: "Measure Phase"
aliases: ["WIQ", "queue", "work in queue", "backlog"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/analyze]
---
# Work in Queue (WIQ)

> The portion of WIP that is waiting (not being actively worked on) in queues before process steps. Queue time is usually the largest component of lead time.

```formula
Queue time at a step ≈ WIQ at that step ÷ throughput of that step   (Little's Law applied locally)
```
**Example:** 90 loan applications wait for underwriting, and underwriting completes 30 per day, so the queue time is about 3 days, while the touch time is about 40 minutes. Attacking the queue (with leveled arrivals, cross-trained staff and smaller batches) shortens lead time far more than speeding up the underwriting itself.

High utilization makes queues explode. Queueing theory shows waiting time grows sharply as utilization approaches 100% (see the computed example in [[Little's Law]]).

## Relationships

- **is part of**: [[Process Flow Metrics]]
- **is a type of**: [[Work in Process (WIP)]]
- **is related to**: [[Little's Law]], [[Waste of Waiting]], [[Work in Process (WIP)]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
