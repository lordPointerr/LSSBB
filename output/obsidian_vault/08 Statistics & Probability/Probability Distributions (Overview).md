---
id: probability_distributions
type: Concept
domain: "Statistics & Probability"
aliases: ["Distributions", "PDF", "PMF", "CDF", "probability density function"]
tags: [lssbb/Concept, domain/statistics]
bok: "ASQ CSSBB V.E.2 · IASSC 2.2"
---
# Probability Distributions (Overview)

> Mathematical models describing how the values of a random variable are distributed. Discrete distributions (binomial, Poisson, hypergeometric, geometric) model counts; continuous distributions (normal, lognormal, exponential, Weibull, uniform, t, χ², F) model measurements and test statistics.

### Vocabulary
- **PMF** (discrete): P(X = x). **PDF** (continuous): a density f(x), where area under the curve = probability. **CDF:** F(x) = P(X ≤ x).
- Parameters define a member of a family: (μ, σ) for the normal, λ for the Poisson, (β, η) for the Weibull.

### Which distribution when?
| Distribution | Models | Typical LSS use |
|---|---|---|
| [[Normal Distribution|Normal]] | Sums of many small effects | Dimensions, weights, averages, capability |
| [[Binomial Distribution|Binomial]] | Number of defectives in n trials | p/np charts, sampling plans, proportions |
| [[Poisson Distribution|Poisson]] | Counts of events in an interval | Defects per unit, c/u charts, arrivals |
| [[Hypergeometric Distribution|Hypergeometric]] | Defectives in a sample without replacement | Acceptance sampling from small lots |
| [[Geometric Distribution|Geometric]] | Trials until the first event | g charts for rare events |
| [[Exponential Distribution|Exponential]] | Time between random events | Constant failure rate, inter-arrival times |
| [[Lognormal Distribution|Lognormal]] | Products of many effects | Repair times, cycle times, particle size |
| [[Weibull Distribution|Weibull]] | Time to failure (flexible shape) | Reliability, non-normal capability |
| [[Uniform Distribution|Uniform]] | Equal likelihood over a range | Rounding error, simulation inputs |
| [[Student's t Distribution|t]], [[Chi-Square (χ²) Distribution|χ²]], [[F Distribution|F]] | Sampling distributions of statistics | Hypothesis tests, confidence intervals, ANOVA |


> [!example] Computed worked example: Gallery of the probability distributions used in Lean Six Sigma

> Shapes of the main distributions, drawn from their exact PDFs and PMFs:
>
> ![[distributions_gallery_18.svg]]
> *Top: continuous models for measurements and lifetimes. Bottom: count models and the sampling distributions behind tests.*


## Relationships

- **is part of**: [[Probability Distributions]]
- **is related to**: [[Binomial Distribution]], [[Normal Distribution]], [[Poisson Distribution]], [[Weibull Distribution]]
- **requires (prerequisite)**: [[Probability Basics]]
- **is a prerequisite for**: [[Hypothesis Testing]], [[Monte Carlo Simulation]], [[Normal Distribution]], [[Sampling Distribution]]
- **is used by**: [[Discrete-Event Simulation]], [[Monte Carlo Simulation]]
