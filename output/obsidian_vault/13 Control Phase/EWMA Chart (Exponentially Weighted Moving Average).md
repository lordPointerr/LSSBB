---
id: ewma_chart
type: Chart
domain: "Control Phase"
aliases: ["EWMA", "exponentially weighted moving average chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
bok: "IASSC 5.2"
---
# EWMA Chart (Exponentially Weighted Moving Average)

> A control chart that plots an exponentially weighted moving average of the observations, zₜ = λxₜ + (1 − λ)zₜ₋₁. It accumulates information over time, so it detects small sustained shifts (about 0.5–2σ) much faster than Shewhart charts, and is fairly robust to non-normality.

```formula
zₜ = λ xₜ + (1 − λ) zₜ₋₁,   z₀ = μ₀
Limits: μ₀ ± L σ √( λ/(2 − λ) · [1 − (1 − λ)^(2t)] )      typical λ = 0.05–0.3, L ≈ 2.7–3
```
**Choosing λ:** a small λ (0.05–0.1) means long memory and good sensitivity to very small shifts. λ = 1 gives the individuals chart.

**Use it when:** you need to detect small drifts (chemical processes, fill weights, environmental monitoring), or as a forecast-based adjustment signal. It is weaker than Shewhart charts for very large sudden shifts, so the two are often used together.


> [!example] Computed worked example: Detecting a small shift: Shewhart vs EWMA vs CUSUM

> Individual measurements with target μ₀ = 50 and known σ = 2. From observation 21 the mean shifts up by **1σ** (to 52), a small, sustained shift (simulated, seed 1954).
>
> | Chart | Settings | First signal (the shift starts at obs. 21) |
> | :--- | :--- | :--- |
> | Shewhart individuals | limits μ₀ ± 3σ | observation 24 |
> | EWMA | λ = 0.2, L = 3.0 | observation 24 |
> | Tabular CUSUM | k = 0.5σ, h = 5σ (K = 1, H = 10) | observation 24 |
>
> In this particular run, all three charts happened to signal at the same point, because an unusually high value appeared early after the shift. A single run can mislead, so the table below repeats the experiment 2,000 times.
>
> | Chart | Average number of points to detect a 1σ shift (2,000 simulated runs) | Median |
> | :--- | ---: | ---: |
> | Shewhart individuals | 44.4 | 31 |
> | EWMA (λ = 0.2, L = 3) | 10.9 | 9 |
> | CUSUM (k = 0.5σ, h = 5σ) | 10.4 | 9 |
>
> **Lesson:** Shewhart charts react quickly to *large* shifts but are slow for *small* ones: averaged over many runs, they need several times as many points as EWMA or CUSUM to flag a 1σ shift. Many control plans therefore use Shewhart limits for big upsets plus EWMA or CUSUM for drift.
>
> ![[ewma_cusum_55.svg]]
> *Grey vertical line: start of the 1σ shift. Circled points are signals.*


## Relationships

- **is part of**: [[Advanced & Special-Purpose Control Charts]]
- **is a type of**: [[Control Chart]]
- **is an alternative to**: [[CUSUM Chart (Cumulative Sum)]], [[Individuals & Moving Range (I-MR) Chart]], [[Moving Average Chart]]
- **is related to**: [[Average Run Length (ARL)]], [[Individuals & Moving Range (I-MR) Chart]], [[Moving Average Chart]]
- **requires (prerequisite)**: [[Average Run Length (ARL)]], [[Control Chart]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
