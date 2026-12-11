---
id: statistical_tolerancing
type: Concept
domain: "Design for Six Sigma (DFSS)"
aliases: ["Statistical tolerance analysis", "Bender method", "inflated RSS"]
tags: [lssbb/Concept, domain/dfss]
---
# Statistical Tolerancing

> Assigning and evaluating tolerances based on the statistical distributions of the part characteristics (process capability) rather than worst-case extremes, typically using RSS or Monte Carlo stack-ups. It requires that the part processes be capable and centred, or that the analysis be inflated for shifts.

### Conditions for safe use
- Part processes are **stable and capable** (for example Cpk ≥ 1.33), and their means are **controlled near nominal** (SPC).
- The characteristics are independent (no common machine or batch effects).
- Enough parts are combined (the CLT helps for 4+ contributors).

### Protecting against mean shifts
A historical rule of thumb multiplies the RSS result by about **1.5** (often associated with Arthur Bender's 1960s work), or adds explicit mean shifts in a Monte Carlo model. Six Sigma's [[1.5 Sigma Shift|1.5σ shift]] is a related idea.

**Contract implication:** suppliers must be held to Cpk and centring requirements, not just "in tolerance", because statistical tolerances assume capability.

<!-- ======================================================== DESIGN TOOLS -->

## Relationships

- **is part of**: [[Tolerance Design]]
- **uses**: [[Process Capability]], [[Tolerance Stack-Up (Worst Case vs RSS)]]
- **is related to**: [[1.5 Sigma Shift]], [[Cpk (Process Capability Index)]], [[Tolerance Stack-Up (Worst Case vs RSS)]]
- **is used by**: [[Tolerance Design (tolerance_design)]]
