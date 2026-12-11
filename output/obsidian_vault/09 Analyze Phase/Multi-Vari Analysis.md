---
id: multi_vari_analysis
type: Tool
domain: "Analyze Phase"
aliases: ["Multi-vari chart", "multivari", "multi-variable chart"]
tags: [lssbb/Tool, domain/analyze, phase/analyze, phase/measure]
bok: "IASSC 3.1"
---
# Multi-Vari Analysis

> A graphical study that samples a process in a structured way (consecutive units at several times, several positions within each unit) and plots the results to show which family of variation (positional, cyclical or temporal) dominates, focusing the search for root causes before formal experiments.

### Procedure
1. Choose the sampling structure. For example, every 2 hours (temporal), take 5 consecutive parts (cyclical), and measure each part at 3 positions (positional).
2. Collect data over enough time to capture the typical total variation, ideally until about 80% of the historical range has been seen.
3. Plot each unit as a vertical line spanning its within-unit measurements. Group consecutive units, connect the group means, and arrange the groups in time order.
4. See which family shows the largest spread:
   - **long lines within units** → positional (within-piece, taper, out-of-round);
   - **big jumps between consecutive units** → cyclical (unit-to-unit, cavity-to-cavity);
   - **big shifts between time groups** → temporal (shift, warm-up, tool wear, lots).

The study was introduced by Leonard Seder (1950) and championed by Dorian Shainin. Quantify each family with [[Variance Components Analysis]], then test the specific causes within the dominant family.


> [!example] Computed worked example: Multi-vari study: positional, cyclical or temporal variation?

> Shaft diameters: every 3 hours, **5 consecutive shafts** were measured at **3 positions** along the shaft (60 measurements; illustrative data with a temperature drift, seed 1950).
>
> | Family of variation | What it compares | Average range (µm) | Variance estimate (µm²) | Share |
> | :--- | :--- | ---: | ---: | ---: |
> | Positional (within part) | 3 positions on the same shaft | 3.8 | 4.44 | 3% |
> | Cyclical (part to part) | consecutive shafts at the same time | 8.7 | 13.86 | 9% |
> | Temporal (time to time) | averages of the 4 time periods | 27.8 | 136.44 | **88%** |
>
> **Conclusion:** the **temporal** family dominates. The diameter grows steadily during the day (warm-up and thermal drift), while within-part taper and part-to-part differences are small. The search for the root cause should focus on time-dependent Xs (coolant temperature, spindle warm-up, tool wear), not on the fixture or the material. This is exactly what the example project found ([[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]]).
>
> ![[multi_vari_example_22.svg]]


## Relationships

- **is part of**: [[Patterns of Variation]]
- **uses**: [[Families of Variation (Positional, Cyclical, Temporal)]]
- **is related to**: [[Families of Variation (Positional, Cyclical, Temporal)]], [[Shainin System (Red X)]], [[Stratification]], [[Variance Components Analysis]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
- **is used by**: [[Shainin System (Red X)]]
- **is illustrated by**: [[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]]
