---
id: shainin_methods
type: Methodology
domain: "Analyze Phase"
aliases: ["Red X", "Shainin", "components search", "paired comparisons", "B vs C", "BOB WOW"]
tags: [lssbb/Methodology, domain/analyze, phase/analyze]
---
# Shainin System (Red X)

> Dorian Shainin's statistical engineering approach that finds the dominant cause of variation (the "Red X") by progressively eliminating families of causes, comparing the best and worst units with few samples, using clue-generation tools such as multi-vari, components search and paired comparisons.

### Key ideas
- **Pareto of causes of variation:** one dominant cause (Red X) usually explains most of the variation, with a second (Pink X) and a third (Pale Pink X).
- **Talk to the parts:** compare **BOB** (best of best) and **WOW** (worst of worst) units instead of guessing.
- **Progressive search:** eliminate whole families of causes with few samples.

### Main tools
| Tool | Use |
|---|---|
| Multi-vari | Which family (positional, cyclical, temporal) holds the Red X? ([[Multi-Vari Analysis]]) |
| Components search | Disassemble and swap components between BOB and WOW assemblies to see which component carries the problem |
| Paired comparisons | Compare several BOB/WOW pairs on many characteristics; rank-based end-count tests |
| Variables search | Screen 5–20 suspect variables efficiently with BOB/WOW settings |
| B vs C | Confirm a "Better" vs "Current" process with very small samples (for example 3 vs 3, all B better than all C) |
| Full factorial | Characterize the interactions among the few remaining variables |

**Note:** the Shainin System is proprietary (Shainin LLC), and statisticians debate some of its tools. Its BOB/WOW contrast thinking is very practical for complex assembled products.

## Relationships

- **is part of**: [[Root Cause Analysis]]
- **was developed / popularized by**: [[Dorian Shainin]]
- **uses**: [[Multi-Vari Analysis]]
- **is related to**: [[Design of Experiments (DOE)]], [[Families of Variation (Positional, Cyclical, Temporal)]], [[Multi-Vari Analysis]]
- **is used in**: [[Analyze Phase]]
