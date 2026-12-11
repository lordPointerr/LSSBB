---
id: steepest_ascent
type: Tool
domain: "Improve Phase"
aliases: ["Steepest ascent", "steepest descent", "path of steepest ascent"]
tags: [lssbb/Tool, domain/improve, phase/improve]
---
# Method of Steepest Ascent

> A sequential optimization technique. Using the coefficients of a fitted first-order model, it makes experimental runs along the path of greatest improvement (step sizes proportional to the coefficients) until the response stops improving, then sets up a new experiment there.

**Example:** a first-order model in coded units is ŷ = 40 + 5x₁ + 2x₂. The direction is proportional to (5, 2). With a step Δx₁ = 1 coded unit, Δx₂ = 0.4. Run at (1, 0.4), (2, 0.8), (3, 1.2), … and convert to natural units. The response rises to a peak at step 4, then falls, so centre the next factorial or CCD around step 4.

## Relationships

- **is part of**: [[Experimental Designs]]
- **is a type of**: [[Response Surface Methodology (RSM)]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Response Surface Methodology (RSM)]]
- **is related to**: [[Evolutionary Operation (EVOP)]]
