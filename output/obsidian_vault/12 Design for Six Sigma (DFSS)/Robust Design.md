---
id: robust_design
type: Methodology
domain: "Design for Six Sigma (DFSS)"
aliases: ["Robust engineering", "Taguchi methods", "robustness", "insensitivity to noise"]
tags: [lssbb/Methodology, domain/dfss]
bok: "ASQ CSSBB IX.C"
---
# Robust Design

> Designing products and processes whose performance stays on target despite noise (manufacturing variation, environmental conditions, customer usage, ageing) by choosing control-factor settings that minimize sensitivity to noise, rather than trying to eliminate the noise itself.

### Taguchi's three stages of design
1. **System design:** choose the technology and concept.
2. **[[Parameter Design (Robust Parameter Design)|Parameter design]]:** choose control-factor nominal values that make performance insensitive to noise. This is the cheapest stage, because it uses non-linearities and control × noise interactions.
3. **[[Tolerance Design (tolerance_design)|Tolerance design]]:** tighten tolerances (at a cost) only where needed.

### Classic illustration: Ina Tile (Japan, 1950s)
A kiln's uneven temperature caused tile dimension variation. Rebuilding the kiln (removing the noise) was expensive. Experiments found that **increasing the lime content** of the clay mix made the tile dimensions far less sensitive to the kiln temperature. The noise remained, but its effect was neutralized at low cost. This story is often used to introduce Taguchi's robust design.

### How robustness shows up in data
A **control × noise interaction:** at one setting of the control factor, the response changes a lot when the noise changes; at another setting, it barely changes. Choose the flat setting, then adjust the mean to target with a factor that affects the mean but not the variation.

## Relationships

- **is part of**: [[Robust Design & Taguchi Methods]]
- **was developed / popularized by**: [[Genichi Taguchi]]
- **uses**: [[Noise Factors]], [[P-Diagram (Parameter Diagram)]], [[Parameter Design (Robust Parameter Design)]], [[Signal-to-Noise (S-N) Ratio]], [[Taguchi Orthogonal Arrays]]
- **is related to**: [[Design for Reliability (DfR)]], [[Design of Experiments (DOE)]], [[Noise Factors]], [[Noise Strategies (Counter-Measures to Noise)]], [[P-Diagram (Parameter Diagram)]], [[Response Optimization & Desirability]], [[Taguchi Loss Function]], [[Taguchi Orthogonal Arrays]], [[Tolerance Design (tolerance_design)]]
- **is used by**: [[DMADOV]]
- **has subtype**: [[Parameter Design (Robust Parameter Design)]]
- **is illustrated by**: [[Takata Airbag Inflator Ruptures]]
