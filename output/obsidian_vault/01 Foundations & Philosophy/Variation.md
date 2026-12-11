---
id: variation
type: Concept
domain: "Foundations & Philosophy"
aliases: ["Process variation", "variability", "dispersion", "spread"]
tags: [lssbb/Concept, domain/foundations]
---
# Variation

> The natural differences between outputs of a process over time. No two products, transactions or service encounters are exactly alike. Variation is the enemy of quality, and Six Sigma's main target.

### Why variation matters
- Customers experience individual outcomes, not averages. A process can hit its average target and still fail customers in its tails.
- Variation creates **defects** (tails beyond specs), **waste** (rework, buffers, inspection), **queues** (variable arrivals and service times) and **unpredictability** (more safety stock, longer quoted lead times).
- [[Genichi Taguchi|Taguchi]] showed that even variation **within** specification causes loss ([[Taguchi Loss Function]]).

### Two kinds of variation (Shewhart, Deming)
| | [[Common Cause Variation|Common cause]] | [[Special Cause Variation|Special cause]] |
|---|---|---|
| Also called | Chance, random, natural, inherent | Assignable, unnatural, exceptional |
| Source | Many small causes built into the system | Specific, identifiable events |
| Pattern | Stable, predictable within limits | Unpredictable: points outside limits, runs, trends |
| Who fixes | Management, by changing the system (DMAIC) | Local people, by finding and removing the cause |
| Wrong response | Reacting to individual points ([[Tampering (Over-adjustment)]]) | Ignoring it as "normal" |

### Measuring variation
[[Range|Range]], [[Variance]], [[Standard Deviation]], [[Coefficient of Variation (CV)]], [[Quartiles, Percentiles & Interquartile Range|IQR]]. Over time: [[Control Chart|control charts]]. By source: [[Variance Components Analysis]], [[Multi-Vari Analysis]], [[Gage Repeatability & Reproducibility (GR&R)]].

### Reducing variation
1. Remove special causes, which makes the process [[Process Stability (Statistical Control)|stable]].
2. Then reduce common-cause variation by changing the system: find the critical Xs (Analyze), set them optimally and make the design robust (Improve: [[Design of Experiments (DOE)|DOE]], [[Robust Design]]), then control them (Control).

## Relationships

- **is part of**: [[Variation & Process Thinking]]
- **is related to**: [[Common Cause Variation]], [[Muda, Mura, Muri (the 3 Ms)]], [[Special Cause Variation]], [[Standard Deviation]], [[Statistical Process Control (SPC)]], [[System of Profound Knowledge]]
- **is a prerequisite for**: [[Control Chart]]
- **is illustrated by**: [[Intel's Copy Exactly!]]
