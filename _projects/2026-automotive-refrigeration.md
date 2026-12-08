---
layout: project
title: Automotive Air Conditioning — Refrigerant Conversion
description: Thermodynamic comparison of R-134a and R-1234yf in an automotive vapor-compression refrigeration system.
technologies:
  - Thermodynamics
  - Refrigeration Cycle Analysis
  - Engineering Calculations
  - Excel
featured: false
image: /assets/images/refrigeration-cycle.svg
imagealt: Four-component automotive vapor-compression refrigeration cycle
---

## Project overview

**Course:** MAE 2210 — Engineering Thermodynamics, Cornell University  
**Date:** December 2026  
**Status:** Draft portfolio write-up

The objective was to evaluate the conversion of an automotive air-conditioning system from R-134a to R-1234yf while maintaining the original cooling capacity and saturation temperatures. The analysis compares operating pressures, refrigerant flow, compressor requirements and cooling performance.

## Given — Design requirements

| Parameter | Value |
|---|---:|
| Evaporator cooling capacity | 6.50 kW |
| Evaporator saturation temperature | 5 °C |
| Condenser saturation temperature | 50 °C |
| Compressor isentropic efficiency | 75% |
| Suction superheat / liquid subcooling | 0 K |

Steady-state operation, negligible pressure losses and kinetic/potential energy changes, and isenthalpic expansion were assumed.

## Find — Engineering objectives

Determine the replacement refrigerant's thermodynamic states and operating pressures, calculate system performance, and quantify the component changes required to preserve cooling capacity.

## Plan — Analysis methodology

1. Obtain saturation properties from the course-supplied R-1234yf tables.
2. Determine the state at each component inlet and outlet using energy balances, saturation quality and compressor efficiency.
3. Calculate cooling effect, mass flow, compressor power, COP, condenser heat rejection and suction volume flow.
4. Compare results with the supplied R-134a baseline.

## Solve — Thermodynamic states

| State | Pressure (bar abs.) | Enthalpy (kJ/kg) | Phase | Quality |
|---|---:|---:|---|---:|
| 1 | 3.731 | 366.52 | Saturated vapor, 5 °C | 1 |
| 2s | 13.023 | 388.59 | Saturated mixture, 50 °C | 0.9722 |
| 2 | 13.023 | 395.95 | Superheated vapor | — |
| 3 | 13.023 | 269.85 | Saturated liquid, 50 °C | 0 |
| 4 | 3.731 | 269.85 | Saturated mixture, 5 °C | 0.3959 |

At state 1, entropy is 1.5987 kJ/(kg·K) and specific volume is 0.048235 m³/kg. The ideal discharge state falls inside the saturation dome in the supplied property data; the actual discharge is superheated.

### Performance comparison

| Parameter | R-134a | R-1234yf | Change |
|---|---:|---:|---:|
| Evaporator pressure (bar abs.) | 3.626 | 3.731 | +2.90% |
| Condenser pressure (bar abs.) | 13.189 | 13.023 | −1.26% |
| Pressure ratio | 3.640 | 3.491 | −4.09% |
| Refrigeration effect (kJ/kg) | 129.20 | 96.67 | −25.18% |
| Mass flow (kg/s) | 0.05031 | 0.06724 | +33.65% |
| Compressor power (kW) | 1.790 | 1.979 | +10.56% |
| Cooling COP | 3.630 | 3.284 | −9.53% |
| Condenser heat rejection (kW) | 8.290 | 8.479 | +2.28% |
| Suction volume flow (m³/h) | 10.19 | 11.676 | +14.58% |
| Compressor displacement (relative) | 1.000 | 1.1458 | +14.58% |

Values are rounded to match the handwritten calculations. Absolute enthalpies for different refrigerants are not directly comparable without consistent reference states.

## Reflection — Engineering implications

The lower refrigerating effect increases the required mass flow. At fixed speed and volumetric efficiency, the compressor requires approximately 14.58% greater displacement. The expansion valve may require resizing or recalibration to accommodate the higher mass flow and changed pressure differential. Compressor power increases while COP decreases, and the condenser must reject additional heat.

This is a simplified thermodynamic comparison, not a validated retrofit design. Actual component selection would require compressor maps, heat exchanger performance, refrigerant compatibility and safety considerations.

## Supporting documentation

**Hand calculations (Parts A–D):** Original handwritten PDF, December 7, 2026. PDF attachment pending upload.

<!-- Once uploaded to assets/documents/refrigeration-hand-calculations.pdf, uncomment:
<p><a href="{{ '/assets/documents/refrigeration-hand-calculations.pdf' | relative_url }}">View handwritten calculations (PDF)</a></p>
-->

## References

- MAE 2210, Automobile Air-Conditioning System assignment: R-134a baseline and conversion to R-1234yf.
- Course-supplied R-1234yf property tables (Chemours Opteon YF).

## AI assistance

AI was used for guided calculation checks, organization and drafting the portfolio presentation. The handwritten calculations document the analysis.
