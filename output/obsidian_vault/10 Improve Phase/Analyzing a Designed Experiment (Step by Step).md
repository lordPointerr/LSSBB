---
id: doe_analysis_steps
type: Methodology
domain: "Improve Phase"
aliases: ["DOE analysis", "analyze factorial design"]
tags: [lssbb/Methodology, domain/improve]
bok: "ASQ CSSBB VII.A.5 · IASSC 4.4"
---
# Analyzing a Designed Experiment (Step by Step)

> The analysis sequence for a DOE: plot the raw data, fit the full model, identify active effects (ANOVA, Pareto or normal plots, Lenth), reduce the model while respecting hierarchy, check the residuals, interpret the main-effect and interaction plots, build the prediction equation, optimize, and confirm.

1. **Look at the data:** run order plot (drift?), outliers, any run that went wrong.
2. **Fit the full model** (all main effects and interactions the design allows).
3. **Identify the active effects:** ANOVA p-values (replicated designs); [[Normal & Pareto Plots of Effects (Lenth's Method)|normal or half-normal plot]] or Lenth's method (unreplicated); a Pareto chart of standardized effects.
4. **Reduce the model:** drop inactive terms, keeping the **hierarchy** (the main effects of included interactions).
5. **Check the residuals** ([[Residual Analysis]]); test curvature with centre points.
6. **Interpret:** [[Main Effects Plot|main effects]] and [[Interaction Plot|interaction plots]]; use the cube plot for 3 factors.
7. **Prediction equation:** in coded units (compare effects) and uncoded units (use in the plant).
8. **Optimize** ([[Response Optimization & Desirability]]), considering cost, robustness and constraints.
9. **Confirm** ([[Confirmation Runs]]), then update the control plan with the new settings and tolerances.

## Relationships

- **is part of**: [[Analyzing Experiments]]
- **uses**: [[Effect Estimation (Contrasts & Yates)]], [[Interaction Plot]], [[Main Effects Plot]], [[Model Selection & Reduction]], [[Normal & Pareto Plots of Effects (Lenth's Method)]], [[Residual Analysis]]
- **is followed by**: [[Confirmation Runs]], [[Response Optimization & Desirability]]
- **is related to**: [[Model Selection & Reduction]], [[Normal & Pareto Plots of Effects (Lenth's Method)]], [[Planning a Designed Experiment]], [[Residual Analysis]]
