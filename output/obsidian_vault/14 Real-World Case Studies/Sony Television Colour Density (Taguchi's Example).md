---
id: case_sony_color_density
type: Case Study
domain: "Real-World Case Studies"
tags: [lssbb/CaseStudy, domain/case_studies]
---
# Sony Television Colour Density (Taguchi's Example)

> In a widely used Taguchi example, Sony TV sets made in Japan and in San Diego met the same colour-density specification, yet US customers preferred the Japanese sets. The Japanese output was normally distributed and centred on target (with a few units outside the specification); the US output was spread uniformly across the tolerance. The case illustrates the loss function and why being on target matters.

### The comparison (as presented in Taguchi-method literature, from a 1979 Japanese newspaper report)
| Plant | Distribution of colour density | Out of specification | Customer perception |
|---|---|---|---|
| Japan | Normal, centred on target, σ ≈ tolerance/6 | About 0.3% | Better |
| San Diego | Roughly **uniform** across the whole tolerance (out-of-spec units adjusted or screened) | ≈ 0% | Worse |

### Why the "worse" plant by conformance was better for customers
The quadratic loss E[L] = k[σ² + (μ − T)²] depends on the variance. With a tolerance of ±5 units:
- **uniform** across the tolerance: σ = 10/√12 ≈ 2.89, so σ² ≈ 8.3;
- **normal** with σ = 10/6 ≈ 1.67: σ² ≈ 2.8.

The uniform distribution carries roughly **three times** the expected loss, even though every unit is "in spec".

### Lessons
Goalpost thinking (in spec = good) misses what customers experience. Measure and reduce **variation around the target** ([[Cpm (Taguchi Capability Index)|Cpm]], [[Taguchi Loss Function]]). Screening out-of-spec units without reducing variation leaves a flat, poor distribution.

<!-- ============================================= FAILURES & ROOT CAUSES -->

## Relationships

- **is part of**: [[Statistics & Data That Changed History]]
- **illustrates**: [[Cpm (Taguchi Capability Index)]], [[Normal Distribution]], [[Taguchi Loss Function]], [[Uniform Distribution]]
- **is associated with**: [[Genichi Taguchi]]
- **is related to**: [[Cpm (Taguchi Capability Index)]], [[Taguchi Loss Function]], [[Uniform Distribution]]
