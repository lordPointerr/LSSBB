---
id: sampling_methods
type: Concept
domain: "Measure Phase"
aliases: ["Sampling", "random sampling", "stratified sampling", "systematic sampling", "cluster sampling"]
tags: [lssbb/Concept, domain/measure, phase/measure]
bok: "ASQ CSSBB V.B.2 · IASSC 3.2"
---
# Sampling Methods

> How to select a subset of a population or process output so that it represents the whole: simple random, stratified, systematic, cluster and rational-subgroup sampling, plus the convenience and judgment samples to avoid when making inferences.

| Method | How | When to use | Caution |
|---|---|---|---|
| **Simple random** | Every item has an equal chance (random numbers) | Homogeneous population with a sampling frame | Needs a list; may miss small subgroups |
| **Stratified** | Divide into strata (shift, product, region), then sample randomly within each | Strata differ; you want precision and representation | Strata must be defined in advance |
| **Systematic** | Every k-th item after a random start | Continuous production, records in sequence | Biased if a cycle coincides with k |
| **Cluster** | Randomly choose whole groups (boxes, branches), measure all inside | Population naturally grouped; travel costly | Less precise if clusters are internally similar |
| **Rational subgroup** | Small groups of consecutive items over time | SPC, short- vs long-term variation | See [[Rational Subgrouping]] |
| **Convenience / judgment** | Whatever is easy or chosen by an "expert" | Exploration only | Not representative; avoid for inference ([[Sampling Bias]]) |

**Process vs population sampling:** for an ongoing process (an enumerative vs analytic study, in Deming's terms), sample **over time**, covering all shifts, products and conditions, so that the sample represents how the process behaves, not just one snapshot.

## Relationships

- **is part of**: [[Data Types & Data Collection]]
- **is related to**: [[Population vs Sample (Parameter vs Statistic)]], [[Rational Subgrouping]], [[Sample Size Determination]], [[Sampling Bias]]
- **is used in**: [[Measure Phase]]
- **is used by**: [[Data Collection Plan]], [[Survey Design]]
- **is illustrated by**: [[The Literary Digest Poll Disaster (1936)]]
