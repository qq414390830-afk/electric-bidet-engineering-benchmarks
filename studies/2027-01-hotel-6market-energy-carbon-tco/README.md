# Six-Market Commercial Hotel Smart Bidet & Electric Bidet Toilet Seat 10-Year Electricity Cost and Grid-Carbon TCO Scenario Dataset (v1.0)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25857733.svg)](https://doi.org/10.5281/zenodo.25857733)
[![Derived From](https://img.shields.io/badge/Derived%20From-10.5281%2Fzenodo.25475968-0f3d5e.svg)](https://doi.org/10.5281/zenodo.25475968)
[![License: CC BY 4.0](https://img.shields.io/badge/Data%20License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

**Archival Version 1.0 DOI:** https://doi.org/10.5281/zenodo.25857733  
**Concept DOI (All Versions):** https://doi.org/10.5281/zenodo.25857732  
**Zenodo Record Page:** https://zenodo.org/records/25857733  

**Creator:** Zezhong Li, Ningbo Heda Sanitary Ware Technology Co., Ltd. (HEDA / Elecbidet), Yuyao, Ningbo, Zhejiang, China  
**Derived From Primary Bench Dataset (`isDerivedFrom`):** https://doi.org/10.5281/zenodo.25475968  
**Hospitality & OEM Specification References:**
- Commercial & Hotel Retrofit (EN): https://www.elecbidet.com/commercial-hotel-bidet-seats/
- Smart Bidet OEM/ODM Factory (EN, MOQ 50): https://www.elecbidet.com/smart-bidet-oem-factory/
- Open GitHub Repository: https://github.com/qq414390830-afk/electric-bidet-engineering-benchmarks

**Release Date:** 2027-01-01 · **Version:** 1.0 · **License:** CC BY 4.0

## Overview

This independent open research dataset models 10-year commercial hotel electricity cost (undiscounted and 5% real Present Value) and Scope 2 grid-carbon differentials comparing **instant (tankless)** versus **storage-tank** Smart Bidet and electric bidet toilet seat platforms across **six major hospitality markets** (**US**, **EU-27** + **Germany** sub-benchmark, **UK**, **Japan**, **South Korea**, and **Australia**).

- **Fixed Measured Inputs (`10.5281/zenodo.25475968`):** Anchor A (vacant/standby, `0` cycles/day): `0.05` vs `0.10 kW·h/day`; Anchor B (`10` wash+dry cycles/day): `0.50` vs `0.60 kW·h/day` at `23 ± 2 °C` ambient and `15 ± 2 °C` inlet water.
- **Transparent Scenario Interpolation:** Intermediate occupied-day frequencies (`2`, `4`, `6` cycles/day), annual occupancy rates (`50%`, `65%`, `75%`, `85%`), and room fleets (`50`, `100`, `200`, `500` rooms) use explicit piecewise-linear interpolation $E(c) = E_0 + (c/10)(E_{10} - E_0)$ and do **not** represent new workshop bench measurements or utility-bill savings guarantees.
- **Official Primary Utility & Carbon Sources:** Verified live against U.S. EIA Table 5.6.B, US EPA eGRID2023, Eurostat `nrg_pc_205` (Band IC, 2026-S1), EEA 2024, UK DESNZ Table 3.4.2 (Q3 2026) & 2026 GHG Conversion Factors, Japan METI EGC/ANRE & MOE SHK FY2024, South Korea KEPCO/EPSIS 2025 & GIR 2023/Dec 2025, Australia AER DMO 2026–27 & DCCEEW NGA Factors 2026, with ECB daily FX rates dated `2026-12-31`.
- **Thermodynamic Boundary:** `03_seasonal_inlet_water_temp_thermodynamic_sensitivity.csv` separately tabulates theoretical sensible-heat water physics ($Q = m c_p \Delta T$, `5–28 °C` inlet water) without conflating physics with bench tests.

## Reproducibility

```bash
python reproduce_hotel_tco_model.py
```

Requires Python 3.9+ standard library only (zero third-party packages).

## File Manifest & SHA-256 Checksums

| Filename | Bytes | SHA-256 |
|---|---:|---|
| `HEDA_6Market_Hotel_Smart_Bidet_10Yr_Energy_Carbon_TCO_Technical_Note_v1.pdf` | 978,483 | `7a55a37af6ab6d2b5d3e1c18f90ee795b8adde9dcee058155d09697358f1c3dc` |
| `HEDA_6Market_Hotel_Smart_Bidet_10Yr_Energy_Carbon_TCO_Technical_Note_v1.md` | 20,053 | `d61353072130a702b5f7231788237165c6b50c31b7e1750e8d3fe3e04741442f` |
| `01_official_6market_commercial_tariffs_and_grid_factors.csv` | 9,063 | `7316e39c309e18943ac7ebed2701899f56eb3aab319d52f1fd607278f5d3e939` |
| `02_hotel_smart_bidet_10yr_tco_scenario_matrix.csv` | 145,457 | `9f3d69aba73ab0d4581a48bc181f4563d132be546a949043ec20420eff8d8474` |
| `03_seasonal_inlet_water_temp_thermodynamic_sensitivity.csv` | 4,648 | `d9e1810026622806f1c2353b51ad915473154f5b70c15d8565c3ba638712d9b5` |
| `reproduce_hotel_tco_model.py` | 31,071 | `142c01c182b54b8e4339699d954fae9513970617348a449da5f430b7ced2a130` |
| `fig01_6market_100room_10yr_electricity_cost_delta.png` | 441,491 | `f84030aad061621538b23c2be2e2b54bc99908c05664d224382cd80f7e0f200b` |
| `fig02_6market_100room_10yr_carbon_delta.png` | 454,963 | `8e22b58019dde6a9d5b0889e66920c90f39d9d1ee4b6c209230b4189dc80b878` |
