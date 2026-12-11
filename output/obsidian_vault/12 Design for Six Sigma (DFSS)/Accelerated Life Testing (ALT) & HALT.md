---
id: accelerated_life_testing
type: Tool
domain: "Design for Six Sigma (DFSS)"
aliases: ["ALT", "HALT", "HASS", "Arrhenius", "acceleration factor", "highly accelerated life test"]
tags: [lssbb/Tool, domain/dfss, phase/measure, phase/improve]
---
# Accelerated Life Testing (ALT) & HALT

> Testing products at elevated stress (temperature, voltage, humidity, vibration, cycling) to produce failures quickly, then extrapolating to normal use with physics-based acceleration models (Arrhenius, inverse power law, Coffin-Manson, Peck). HALT uses step stresses to find design weaknesses rather than to predict life.

### Arrhenius model (temperature)
```formula
AF = exp[ (Eₐ / k) × (1/T_use − 1/T_stress) ]      k = 8.617 × 10⁻⁵ eV/K,  T in kelvin
```
**Example:** Eₐ = 0.7 eV, use 40 °C (313.15 K), test 100 °C (373.15 K). AF = exp[8,123 × (0.0031934 − 0.0026799)] = exp(4.17) ≈ **65**. 1,000 test hours ≈ 65,000 field hours, if the failure mechanism is the same at both temperatures, which must be checked.

### Other models
Inverse power law (voltage, load) · Coffin-Manson (thermal cycling fatigue) · Peck (temperature-humidity) · Eyring (multiple stresses).

### HALT / HASS
- **HALT:** step-stress to operating and destruct limits to find weak points and widen design margins. It finds weaknesses; it does not estimate life.
- **HASS:** a production screen within the margins that HALT has proven.

## Relationships

- **is part of**: [[Reliability Engineering Basics]]
- **uses**: [[Weibull Analysis (Life Data Analysis)]]
- **is related to**: [[Burn-In & Environmental Stress Screening]], [[Design for Reliability (DfR)]], [[Weibull Analysis (Life Data Analysis)]]
- **is used in**: [[Improve Phase]], [[Measure Phase]]
- **is used by**: [[Design for Reliability (DfR)]]
