---
id: mixture_designs
type: Methodology
domain: "Improve Phase"
aliases: ["Mixture experiments", "simplex lattice", "simplex centroid", "extreme vertices", "formulation DOE"]
tags: [lssbb/Methodology, domain/improve]
---
# Mixture Designs

> Experimental designs for formulations in which the factors are proportions of ingredients that must sum to 1 (100%). They include simplex-lattice, simplex-centroid and extreme-vertices (constrained) designs, analyzed with Scheffé polynomial models.

**Why special:** you cannot change one ingredient without changing at least one other, so ordinary factorial designs do not apply.

**Example:** a cleaning solution of surfactant (x₁), solvent (x₂) and water (x₃), with x₁ + x₂ + x₃ = 1. A **simplex-centroid** design runs the pure blends, the 50/50 blends and the 1/3–1/3–1/3 blend. Constraints such as "water ≥ 60%" lead to **extreme vertices** designs.

**Scheffé quadratic model:** ŷ = Σ bᵢxᵢ + Σ bᵢⱼxᵢxⱼ (no intercept). Blending terms show synergy or antagonism.

**Applications:** food recipes, paints and coatings, concrete, pharmaceuticals, alloys, fuels.

## Relationships

- **is part of**: [[Experimental Designs]]
- **is related to**: [[Response Surface Methodology (RSM)]]
