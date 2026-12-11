---
id: gage_rr_nested
type: Tool
domain: "Measure Phase"
aliases: ["Nested GR&R", "destructive gage study", "hierarchical gage R&R"]
tags: [lssbb/Tool, domain/measure, phase/measure]
---
# Nested Gage R&R (Destructive Testing)

> A Gage R&R design for destructive or one-time measurements, where each part can be measured only once. Each appraiser measures different (but assumed homogeneous) parts from a common batch, so parts are nested within appraisers and the operator×part interaction cannot be estimated.

### When to use it
Tensile and burst tests, chemical assays, crash tests, taste tests: any measurement that destroys or changes the part.

### Design
- Create batches of very similar "parts", for example consecutive pieces from the same production lot, or splits of one homogeneous sample.
- Each operator gets their own batches, and each batch provides several pieces for "repeated" measurements.
- The model is: measurement = operator + part(operator) + error.

**Key assumption:** pieces within a batch are essentially identical, so within-batch variation is attributed to repeatability. If that is false, repeatability is overestimated (a conservative result).

## Relationships

- **is part of**: [[Measurement System Analysis]]
- **is a type of**: [[Gage Repeatability & Reproducibility (GR&R)]]
- **uses**: [[Variance Components Analysis]]
- **is used in**: [[Measure Phase]]
- **is related to**: [[Variance Components Analysis]]
