---
id: split_plot_design
type: Methodology
domain: "Improve Phase"
aliases: ["Split plot", "restricted randomization", "hard-to-change factors"]
tags: [lssbb/Methodology, domain/improve]
---
# Split-Plot Design

> A design with restricted randomization, used when some factors are hard or expensive to change (whole-plot factors) and others are easy to change (subplot factors). Easy-to-change factors are randomized within each setting of the hard ones, and the analysis uses two error terms.

**Example:** furnace temperature (hard to change: hours to stabilize) and part coating type and orientation (easy to change). Set the furnace temperature, run all the coating and orientation combinations in random order, then change temperature, and so on.

**Critical point:** analyzing a split-plot as if it were completely randomized gives **wrong p-values**. Whole-plot effects look more significant than they are, and subplot effects less. Use split-plot analysis (mixed models with whole-plot and subplot error terms).

Origin: agricultural field trials (Fisher's era), where irrigation was applied to whole plots and varieties to sub-plots.

## Relationships

- **is part of**: [[Experimental Designs]]
- **is related to**: [[Full Factorial Design (2ᵏ)]], [[Randomization]]
