---
id: correlation_vs_causation
type: Concept
domain: "Analyze Phase"
aliases: ["Spurious correlation", "confounding", "lurking variable", "Bradford Hill criteria"]
tags: [lssbb/Concept, domain/analyze]
bok: "ASQ CSSBB VI.A.1"
---
# Correlation vs Causation

> An observed association between two variables does not prove that one causes the other. It may come from confounding (a lurking third variable), reverse causation, coincidence, selection effects or shared trends. Causation is best established by designed experiments.

### Why correlations mislead
| Mechanism | Example |
|---|---|
| **Confounding / lurking variable** | Ice-cream sales and drownings both rise in summer, driven by temperature |
| **Reverse causation** | Hospitals with more doctors per patient have higher death rates, because sicker patients go to bigger hospitals |
| **Coincidence / data dredging** | Test enough variables and some will correlate by chance ([[Multiple Comparisons Problem]]) |
| **Common trend over time** | Any two series that grow over the years correlate |
| **Selection effects** | Studying only survivors ([[Abraham Wald and Survivorship Bias (WWII)]]) |

**Real published curiosity:** in 2012 the *New England Journal of Medicine* published a tongue-in-cheek note by Franz Messerli showing a strong correlation (r ≈ 0.79) between countries' chocolate consumption and their Nobel laureates per capita. It is a vivid lesson in confounding (national wealth).

### Building a causal case
- **Experiment:** randomized, controlled changes of X ([[Design of Experiments (DOE)|DOE]], on/off tests). This is the gold standard.
- **Bradford Hill considerations** (1965, epidemiology): strength, consistency, specificity, temporality (cause precedes effect), dose-response gradient, plausibility, coherence, experimental evidence, analogy.
- **Mechanism:** physics, chemistry or process knowledge explaining *how* X affects Y.

## Relationships

- **is part of**: [[Correlation & Regression]]
- **is related to**: [[Correlation (Pearson r)]], [[Design of Experiments (DOE)]], [[Root Cause Verification]], [[Scatter Diagram]], [[Space Shuttle Challenger- O-Rings, Cold and Data (1986)]], [[Stratification]]
- **is illustrated by**: [[Abraham Wald and Survivorship Bias (WWII)]], [[John Snow and the Broad Street Pump (London, 1854)]], [[Stratification]]
