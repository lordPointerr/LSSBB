---
id: histogram
type: Chart
domain: "Statistics & Probability"
aliases: ["Frequency distribution", "frequency histogram"]
tags: [lssbb/Chart, domain/statistics, phase/measure, phase/analyze]
bok: "ASQ CSSBB V.D.3 · IASSC 2.2"
---
# Histogram

> A bar chart of the frequency of continuous data falling into consecutive intervals (bins). It shows the shape, centre, spread and unusual patterns (skew, bimodality, truncation, outliers) of a distribution, often with the specification limits drawn on it.

### Shapes and what they suggest
| Shape | Possible meaning |
|---|---|
| Bell-shaped, symmetric | Common-cause process, approximately normal |
| Right-skewed (long upper tail) | Natural lower bound (time, roundness), lognormal / Weibull |
| **Bimodal** (two peaks) | Mixture: two machines, shifts, suppliers. Stratify |
| **Plateau** (flat top) | Mixture of several shifted processes, or drift |
| **Comb** (alternating high/low bars) | Rounding or measurement resolution, or poor bin width |
| **Truncated / cliff edge at a spec limit** | Sorting or inspection removed parts, or data "flinching" at the limit |
| **Isolated island** | Outliers or a special cause |

**Tips:** use at least 50–100 data points; choose about √n bins (or Sturges: 1 + 3.3·log₁₀ n); draw the LSL, USL and target; remember a histogram hides **time order**, so pair it with a run or control chart.


> [!example] Computed worked example: Histogram and box plots: fill weights from three filling heads

> Illustrative data: 80 bottles from each of 3 filling heads (target 502 g, specification 498–506 g).
>
> | Group | n | Mean | Median | s | Min | Max | Out of spec |
> | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
> | Head A | 80 | 502.07 | 502.04 | 1.09 | 499.5 | 504.4 | 0 |
> | Head B | 80 | 501.72 | 501.84 | 1.30 | 498.1 | 504.8 | 0 |
> | Head C | 80 | 503.32 | 503.44 | 1.56 | 500.0 | 507.0 | 3 |
> | All | 240 | 502.37 | 502.17 | 1.49 | 498.1 | 507.0 | 3 |
>
> The combined histogram looks roughly bell-shaped but slightly right-heavy. Only the **stratified box plots** reveal that head C runs about 1.5 g high, which uses up most of the upper tolerance. One-way ANOVA confirms the difference (F = 32.1, p < 0.0001). Action: re-centre head C. A histogram alone hides the stratification.
>
> ![[histogram_boxplot_14.svg]]


## Relationships

- **is part of**: [[Graphical Methods]]
- **is a type of**: [[Seven Basic Quality Tools]]
- **is related to**: [[Box Plot (Box-and-Whisker)]], [[Check Sheet]], [[Dot Plot - Individual Value Plot]], [[Mode]], [[Normal Probability Plot]], [[Process Capability]], [[Stem-and-Leaf Plot]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
- **receives input from**: [[Check Sheet]]
