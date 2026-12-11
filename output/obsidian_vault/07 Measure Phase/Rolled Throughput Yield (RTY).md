---
id: rolled_throughput_yield
type: Metric
domain: "Measure Phase"
aliases: ["RTY", "rolled yield", "rolled first-pass yield"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/control]
bok: "IASSC 1.2 · ASQ CSSBB V.A"
---
# Rolled Throughput Yield (RTY)

> The probability that a unit passes through all process steps defect-free the first time, calculated as the product of the first-pass yields of each step (or e^(−total DPU)). It reveals how quality losses compound across a process.

```formula
RTY = FPY₁ × FPY₂ × … × FPYₙ        ≈ e^(−Σ DPUᵢ)
```
**Why it matters:** ten steps each with a 95% FPY give RTY = 0.95¹⁰ = **59.9%**. Four in ten units need rework somewhere, even though every step "looks" good. Complex processes need very high step yields, which is the core argument for Six Sigma quality at each step.


> [!example] Computed worked example: DPU, DPMO, first-pass yield and rolled throughput yield for a 5-step PCB process

> Illustrative data: 1,000 boards; defects found at each step; opportunities per board at each step. FPY per step uses the Poisson model FPY = e^(−DPU).
>
> | Step | Defects | Opp./unit | DPU | DPMO | σ level | FPY |
> | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
> | Solder paste print | 40 | 200 | 0.040 | 200 | 5.04 | 96.08% |
> | Component placement | 25 | 150 | 0.025 | 167 | 5.09 | 97.53% |
> | Reflow soldering | 60 | 200 | 0.060 | 300 | 4.93 | 94.18% |
> | Manual through-hole | 35 | 20 | 0.035 | 1,750 | 4.42 | 96.56% |
> | Final test & pack | 15 | 10 | 0.015 | 1,500 | 4.47 | 98.51% |
>
> - Total DPU = 0.175, so **RTY = e^(−0.175) = 83.9%**: about 16 boards in 100 need at least one repair (the [[Hidden Factory]]).
> - Overall DPMO = 175 ÷ (1,000 × 580) × 10⁶ = **302**, about **4.93σ**.
> - Normalized yield = RTY^(1/5) = **96.56%** per step.
> - Note the contrast: the DPMO looks excellent (4.9σ) because there are many opportunities per board, yet 16% of boards need rework. Choose the metric that answers your question.
>
> ![[dpmo_rty_7.svg]]


## Relationships

- **is part of**: [[Defect, Yield & Sigma Metrics]]
- **uses**: [[Defects per Unit (DPU)]], [[First Pass Yield (FPY)]]
- **is related to**: [[Defects per Unit (DPU)]], [[Hidden Factory]], [[Multiplication Rule & Independence]], [[Normalized Yield]], [[Sigma Level (Process Sigma)]]
- **requires (prerequisite)**: [[Defects per Unit (DPU)]], [[First Pass Yield (FPY)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **contrasts with**: [[First Pass Yield (FPY)]]
- **is used by**: [[Normalized Yield]]
