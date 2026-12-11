---
id: sigma_conversion_table
type: Tool
domain: "Measure Phase"
aliases: ["Sigma table", "DPMO to sigma", "sigma calculator"]
tags: [lssbb/Tool, domain/measure, phase/measure, phase/control]
---
# Sigma Conversion Table (DPMO ↔ σ)

> A lookup table converting DPMO, yield or defect rate into the sigma level (with the conventional 1.5σ shift) and back.

Conversion formulas:

```formula
Sigma level = Φ⁻¹(1 − DPMO/10⁶) + 1.5          DPMO = (1 − Φ(σ − 1.5)) × 10⁶
```


> [!example] Computed worked example: Sigma level ↔ DPMO ↔ yield (1.5σ shift convention)

> Computed with DPMO = (1 − Φ(σ − 1.5)) × 10⁶:
>
> | Sigma level (short-term) | Long-term Z | DPMO | Yield |
> | ---: | ---: | ---: | ---: |
> | 1.0 | -0.5 | 691,462 | 30.85375% |
> | 1.5 | 0.0 | 500,000 | 50.00000% |
> | 2.0 | 0.5 | 308,538 | 69.14625% |
> | 2.5 | 1.0 | 158,655 | 84.13447% |
> | 3.0 | 1.5 | 66,807 | 93.31928% |
> | 3.5 | 2.0 | 22,750 | 97.72499% |
> | 4.0 | 2.5 | 6,210 | 99.37903% |
> | 4.5 | 3.0 | 1,350 | 99.86501% |
> | 5.0 | 3.5 | 233 | 99.97674% |
> | 5.5 | 4.0 | 32 | 99.99683% |
> | 6.0 | 4.5 | 3.4 | 99.99966% |
>
> Reverse lookup, sigma level = Φ⁻¹(1 − DPMO/10⁶) + 1.5:
>
> | DPMO | Long-term Z | Sigma level |
> | ---: | ---: | ---: |
> | 500,000 | 0.00 | 1.50 |
> | 308,538 | 0.50 | 2.00 |
> | 100,000 | 1.28 | 2.78 |
> | 66,807 | 1.50 | 3.00 |
> | 10,000 | 2.33 | 3.83 |
> | 6,210 | 2.50 | 4.00 |
> | 1,000 | 3.09 | 4.59 |
> | 233 | 3.50 | 5.00 |
> | 100 | 3.72 | 5.22 |
> | 10 | 4.26 | 5.76 |
> | 3.4 | 4.50 | 6.00 |
>
> ![[sigma_table_8.svg]]


<!-- ------------------------------------------------------------- data -->

## Relationships

- **is part of**: [[Defect, Yield & Sigma Metrics]]
- **uses**: [[1.5 Sigma Shift]], [[Standard Normal Distribution & Z-Scores]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is related to**: [[Defects per Million Opportunities (DPMO)]], [[Sigma Level (Process Sigma)]]
