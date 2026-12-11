---
id: data_coding
type: Tool
domain: "Measure Phase"
aliases: ["Coding data", "coded units", "coded values"]
tags: [lssbb/Tool, domain/measure, phase/measure]
---
# Data Coding

> Transforming raw data into a more convenient form, for example by subtracting a constant, multiplying by a factor, or mapping categories and factor levels to codes (such as −1/+1 in DOE), while understanding how coding affects statistics.

### Effects of linear coding (x' = (x − a) ÷ b)
- Mean: x̄' = (x̄ − a) ÷ b, so decode with x̄ = b·x̄' + a.
- Standard deviation: s' = s ÷ |b|. The **additive** constant does not change the spread, so decode with s = |b|·s'.
- Capability ratios (Cp, Cpk) are unchanged if the specification limits are coded the same way.

**Example:** shaft diameters of 25.0123, 25.0087 … mm are recorded as microns from nominal: x' = (x − 25.000) × 1,000, giving 12.3, 8.7, … This is easier to record and less error-prone. A coded mean of 10.2 µm decodes to 25.0102 mm.

**DOE coding:** factor levels low/high → −1/+1, with the centre at 0. This makes effects comparable and the design orthogonal ([[DOE Terminology]]).

## Relationships

- **is part of**: [[Data Types & Data Collection]]
- **is related to**: [[DOE Terminology]], [[Data Transformation]]
- **is used in**: [[Measure Phase]]
