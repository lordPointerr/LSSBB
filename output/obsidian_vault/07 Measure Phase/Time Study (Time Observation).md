---
id: time_study
type: Tool
domain: "Measure Phase"
aliases: ["Time observation", "stopwatch study", "work measurement", "work sampling"]
tags: [lssbb/Tool, domain/measure, phase/measure]
---
# Time Study (Time Observation)

> Directly observing and timing repeated cycles of a task, broken into work elements, to establish actual cycle times and their variation, identify waste and set standard times for line balancing and standard work.

### Procedure (Lean time observation)
1. Explain the purpose to the operator. You are studying the process, not judging the person.
2. Break the job into **work elements** with clear start and stop points.
3. Time 10 or more cycles (or video them). Record each element's time.
4. Note abnormalities (waiting for material, a fault) separately.
5. For each element, examine the **variation** (range) and the lowest repeatable time. Large variation points to an unstable method.
6. Summarize the cycle time (mean and range) and compare it with takt.

### Industrial engineering standard time
```formula
Normal time = Observed time × Performance rating
Standard time = Normal time × (1 + Allowances)   (personal, fatigue, delay)
```
**Work sampling** (random observations of what people are doing) estimates the proportions of time spent in each activity, without continuous timing.

**Hawthorne effect:** people may work differently when observed. Observe long enough, and explain the purpose.

<!-- ----------------------------------------------------------- yields -->

## Relationships

- **is part of**: [[Process Analysis & Mapping Tools]]
- **is related to**: [[1911 · Taylor's Principles of Scientific Management]], [[Cycle Time]], [[Line Balancing]], [[Standard Work (Standardized Work)]], [[Standard Work Combination Sheet]], [[Yamazumi Chart]]
- **is used in**: [[Measure Phase]]
- **is used by**: [[Line Balancing]], [[Standard Work (Standardized Work)]], [[Waste Analysis]]
- **is a prerequisite for**: [[Line Balancing]]
