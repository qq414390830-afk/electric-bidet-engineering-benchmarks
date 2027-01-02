# Electric Bidet Toilet Seat Factory Engineering Benchmarks

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25475968.svg)](https://doi.org/10.5281/zenodo.25475968)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25857733.svg)](https://doi.org/10.5281/zenodo.25857733)
[![License: CC BY 4.0](https://img.shields.io/badge/Data%20License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

## Manufacturer & Engineering Source

Open first-party factory engineering benchmark datasets, reproducible hospitality energy/carbon TCO models, technical notes, and photographic packaging evidence published by **[Ningbo Heda Sanitary Ware Technology Co., Ltd. (HEDA / Elecbidet)](https://www.elecbidet.com/)** — a dedicated **Smart Bidet**, **Smart Toilet Seat**, and **Electric Bidet Seat** OEM/ODM factory in Yuyao, Ningbo, China.

![HEDA Series 3 Smart Bidet & Electric Bidet Toilet Seat with Optional Ambient Light, Wireless Remote and Handheld Spray — Ningbo Heda Sanitary Ware Technology Co., Ltd. (OEM/ODM Factory, MOQ 50)](assets/heda-series3-smart-bidet-toilet-seat-oem-ningbo-heda.jpg)

- **Verified OEM/ODM Platform Baseline:** Standard platform OEM/private-label starts at **MOQ 50 units** (laser logo marking / logo printing + custom retail cartons), operating on **0.08–0.8 MPa (0.8–8.0 bar)** direct-feed inlet water pressure specification, with **in-house PP injection molding** (no UF/Duroplast), **instant-heating (tankless) and storage-tank platforms**, and **full resin-potted main control PCBs (IPX4 waterproof protection)** (note: `0.08–0.8 MPa` is the general product operating inlet-pressure rating across factory manuals; bench inlet pressure was not recorded in the v1.0 bench dataset).

### Published Archival Datasets & Dual-DOI Index

| Study | Scope & Methodology | Release Date | Permanent Version 1.0 DOI | Concept DOI | Repository Path |
|---|---|---|---|---|---|
| **Study 1 — Factory Bench Benchmark** | First-party workshop bench measurements: instant vs. storage-tank energy (`0.50`/`0.05` vs. `0.60`/`0.10 kW·h/day`), 7-mode wash flow rates (`520–730 ml/min`), mass (`3.5`/`5.3 kg`), and `1.0 m` 10-drop molded EPS baseline | 2026-12-21 | [`10.5281/zenodo.25475968`](https://doi.org/10.5281/zenodo.25475968) | [`10.5281/zenodo.25475967`](https://doi.org/10.5281/zenodo.25475967) | Repository root ([Technical Note PDF](HEDA_Electric_Bidet_Seat_Factory_Benchmark_Technical_Note_v1.pdf)) |
| **Study 2 — 6-Market Commercial Hotel 10-Yr Energy & Carbon TCO** | Deterministic 448-scenario 10-year hotel electricity cost (undiscounted & 5% PV) & Scope 2 grid-carbon model across US, EU-27 (+DE), UK, JP, KR, AU (`isDerivedFrom` `10.5281/zenodo.25475968`) + water thermodynamic boundary ($Q=mc_p\Delta T$) | 2027-01-01 | [`10.5281/zenodo.25857733`](https://doi.org/10.5281/zenodo.25857733) | [`10.5281/zenodo.25857732`](https://doi.org/10.5281/zenodo.25857732) | [`studies/2027-01-hotel-6market-energy-carbon-tco/`](studies/2027-01-hotel-6market-energy-carbon-tco/) |

### Official 4-Language OEM/ODM Factory & Hospitality Retrofit Specifications

| Language | Scope | Official Page |
|---|---|---|
| **EN** | OEM Factory (`China Smart Bidet & Smart Toilet Seat OEM Factory, MOQ 50`) | https://www.elecbidet.com/smart-bidet-oem-factory/ |
| **EN** | Commercial & Hotel Retrofit | https://www.elecbidet.com/commercial-hotel-bidet-seats/ |
| **JA** | OEM工場（中国・寧波 温水洗浄便座・温水便座 小ロットMOQ 50台 OEM/ODM｜寧波赫達） | https://www.elecbidet.com/ja/smart-bidet-oem-factory-ja/ |
| **JA** | ホテル・業務用 温水洗浄便座 | https://www.elecbidet.com/ja/commercial-hotel-bidet-seats-ja/ |
| **KO** | OEM 공장（중국 닝보 전자식·직수형·방수 비데 소량 MOQ 50대 OEM/ODM） | https://www.elecbidet.com/ko/smart-bidet-oem-factory-ko/ |
| **KO** | 호텔용·업소용 비데 | https://www.elecbidet.com/ko/commercial-hotel-bidet-seats-ko/ |
| **ZH-Hant** | OEM 代工廠（中國寧波免治馬桶座・免治馬桶蓋 小量 MOQ 50 台貼牌代工） | https://www.elecbidet.com/zh/smart-bidet-oem-factory-zh-hant/ |
| **ZH-Hant** | 飯店與商用免治馬桶座 | https://www.elecbidet.com/zh/commercial-hotel-bidet-seats-zh-hant/ |

---

## Study 2 Highlight (2027-01): Six-Market Commercial Hotel 10-Year Energy & Carbon TCO

Full reproducible archive: [`studies/2027-01-hotel-6market-energy-carbon-tco/`](studies/2027-01-hotel-6market-energy-carbon-tco/) · Zenodo DOI: https://doi.org/10.5281/zenodo.25857733

- **Reproduce all 3 CSV datasets (zero third-party dependencies):**
  ```bash
  python studies/2027-01-hotel-6market-energy-carbon-tco/reproduce_hotel_tco_model.py
  ```
- **100-Room Hotel Reference (75% Annual Occupancy, 6 Occupied-Day Cycles/Day, 26,462.5 kW·h Saved Over 10 Years / -22.31%, ECB FX 2026-12-31):**
  - **United Kingdom (DESNZ Table 3.4.2 Q3 2026 Small/Medium incl. CCL; DESNZ 2026 GHG):** **USD 9,812.74** (GBP 7,722.26; PV@5% USD 7,577.14) | **3.47 t CO2e** avoided (highest OpEx delta, lowest carbon delta).
  - **Australia (AER DMO 2026–27 Ausgrid ex-GST; DCCEEW NGA 2026 National):** **USD 7,052.93** (AUD 10,880.90; PV@5% USD 5,446.08) | **15.61 t CO2e** avoided (highest carbon delta).
  - **Germany (EU Sub-Benchmark — Eurostat `nrg_pc_205` Band IC 2026-S1 ex-VAT; EEA 2024):** **USD 5,764.57** (EUR 5,445.98; PV@5% USD 4,451.25) | **7.97 t CO2e** avoided.
  - **EU-27 Average (Eurostat `nrg_pc_205` Band IC 2026-S1 ex-VAT; EEA 2024):** **USD 5,041.90** (EUR 4,763.25; PV@5% USD 3,893.22) | **4.85 t CO2e** avoided.
  - **Japan (METI EGC FY2025 HV + ANRE FY2026 FIT ex-tax; MOE SHK FY2024):** **USD 3,961.29** (JPY 644,097; PV@5% USD 3,058.80) | **11.19 t CO2** avoided.
  - **United States (EIA Table 5.6.B 2026 YTD Commercial; EPA eGRID2023):** **USD 3,723.27** (PV@5% USD 2,875.01) | **9.25 t CO2e** avoided.
  - **South Korea (KEPCO/EPSIS 2025 General; GIR 2023/Dec 2025):** **USD 3,440.21** (KRW 4,569,809; PV@5% USD 2,656.44) | **11.04 t CO2e** avoided.
- **Technical Note PDF:** [`HEDA_6Market_Hotel_Smart_Bidet_10Yr_Energy_Carbon_TCO_Technical_Note_v1.pdf`](studies/2027-01-hotel-6market-energy-carbon-tco/HEDA_6Market_Hotel_Smart_Bidet_10Yr_Energy_Carbon_TCO_Technical_Note_v1.pdf)

---

## Study 1 (2026-12): Primary Factory Bench Baselines (`10.5281/zenodo.25475968`)

### 1. Daily Electrical Energy Consumption (Instant vs. Storage-Tank)

Measured under controlled ambient (`23 ± 2 °C`) and inlet water (`15 ± 2 °C`) temperatures. Full CSV: [`01_energy_consumption_instant_vs_storage.csv`](01_energy_consumption_instant_vs_storage.csv).

| Heating Platform | Active (10 wash + warm-air dry cycles/day) | Standby (0 wash/dry cycles/day) | Derived Active (×365 d) | Derived Standby (×365 d) |
|---|---:|---:|---:|---:|
| **Instant Heating (Tankless)** | **0.50 kW·h/day** | **0.05 kW·h/day** | 182.50 kW·h/yr | 18.25 kW·h/yr |
| **Storage-Tank Heating** | **0.60 kW·h/day** | **0.10 kW·h/day** | 219.00 kW·h/yr | 36.50 kW·h/yr |
| **Arithmetic Delta (Instant vs. Storage)** | **-0.10 kW·h/day (-16.7%)** | **-0.05 kW·h/day (-50.0%)** | -36.50 kW·h/yr | -18.25 kW·h/yr |

#### Multi-Room Hospitality Extrapolation Tool

Run [`hotel_energy_estimator.py`](hotel_energy_estimator.py) (Python 3 standard library only) for any hotel room count and occupancy rate:

```bash
python hotel_energy_estimator.py --rooms 100 --occupancy 0.70
```

At 100 rooms and 70% occupancy, direct bench extrapolation yields `36.50 kW·h/day` (`13,322.5 kW·h/yr`) for instant heating versus `45.00 kW·h/day` (`16,425.0 kW·h/yr`) for storage-tank heating (`-8.50 kW·h/day` / `-18.9%` modeled delta; arithmetic bench extrapolation only, not a field-metered hotel study).

### 2. Wash Water Flow Rates Across 7 Operating Modes

Full CSV: [`02_wash_water_flow_rates.csv`](02_wash_water_flow_rates.csv).

| Mode ID | Wash Mode | Intensity | Measured Flow (ml/min) | Derived Flow (L/min) |
|---|---|---|---:|---:|
| M01 | Posterior wash | Low | **520** | 0.520 |
| M02 | Posterior wash | Medium | **590** | 0.590 |
| M03 | Posterior wash | High | **635** | 0.635 |
| M04 | Assisted bowel / enema wash | Dedicated mode | **730** | 0.730 |
| M05 | Feminine wash | Low | **570** | 0.570 |
| M06 | Feminine wash | Medium | **630** | 0.630 |
| M07 | Feminine wash | High | **710** | 0.710 |

### 3. Unit Weight & 1.0 m Packaging Drop-Test Baseline

Full CSV: [`03_packaging_weight_and_drop_test.csv`](03_packaging_weight_and_drop_test.csv).

- **Product Net Weight:** `3.5 kg`
- **Packaged Gross Weight:** `5.3 kg` (`1.8 kg` derived packaging & accessories tare)
- **Molded EPS Foam Minimum Wall Thickness:** `>13 mm` (two-piece contoured EPS blocks)
- **Drop-Test Protocol:** `1.0 m` height, `1 corner + 3 edges + 6 faces` (`10` drops total)
- **Post-Drop Result:** `PASS` — zero exterior/interior physical anomaly upon unboxing, and all operating functions normal upon power-on test
- **Pictured Domestic Carton Stack Mark:** `6` layers maximum

Unedited factory evidence archived in this repository:

- [`fig00_factory_test_record_table.png`](fig00_factory_test_record_table.png) — Original internal factory test summary record
- [`fig01_packaging_kit_eps_unboxing.jpg`](fig01_packaging_kit_eps_unboxing.jpg) — Molded EPS foam kit unboxing photo
- [`fig02_post_drop_carton_inspection.jpg`](fig02_post_drop_carton_inspection.jpg) — Post-drop outer corrugated carton photo

---

## 4. Scope, Manufacturing Ground Truth & Regulatory Disclosure

- **Manufacturing Scope:** Ningbo Heda Sanitary Ware Technology Co., Ltd. runs in-house **polypropylene (PP) injection molding** (urea-formaldehyde / UF compression molding is not offered), builds **both instant-heating and storage-tank platforms**, applies **full resin potting (`IPX4`)** on main control PCBs, and ships standard export containers **100% floor-loaded** (no wooden pallets by factory default).
- **Internal Benchmark & Scenario Limitations:** Study 1 measurements reflect first-party internal factory bench reference tests, **not** accredited third-party certification reports (UL/cUPC/IAPMO/ISTA). Unrecorded secondary parameters (inlet supply pressure, per-cycle wash/dry duration, heater wattage, multi-unit replicate counts) are omitted rather than estimated. Study 2 scenario outputs are deterministic piecewise-linear interpolations and first-principles thermodynamic boundaries derived from Study 1 and do **not** constitute guaranteed hotel utility-bill savings.
- **Domestic vs. Export Carton Markings:** Reference photos (`fig01`, `fig02`) show a China domestic `220 V / 50 Hz` unit and carton (`CCC` mark, Ping An domestic product liability notice, Chinese 3-pin plug) strictly to document EPS cavity geometry and post-drop carton condition. Those domestic markings apply exclusively to China domestic units; export OEM shipments follow destination-market specifications and certifications.

---

## 5. How to Cite

**Study 1 (Primary Factory Bench Benchmark Dataset, v1.0):**
> Li, Z. (2026). *Electric Bidet Toilet Seat Factory Engineering Benchmark Dataset: Instant vs. Storage-Tank Energy Consumption, Multi-Mode Wash Flow Rates, and 1.0 m Packaging Drop-Test Baseline* (Version 1.0) [Dataset]. Ningbo Heda Sanitary Ware Technology Co., Ltd. Zenodo. https://doi.org/10.5281/zenodo.25475968

**Study 2 (Six-Market Commercial Hotel 10-Year Electricity Cost & Grid-Carbon TCO Scenario Dataset, v1.0):**
> Li, Z. (2027). *Six-Market Commercial Hotel Smart Bidet and Electric Bidet Toilet Seat 10-Year Electricity Cost and Grid-Carbon TCO Scenario Dataset: Instant (Tankless) vs. Storage-Tank Heating Across US, EU, UK, Japan, South Korea, and Australia* (Version 1.0) [Dataset]. Ningbo Heda Sanitary Ware Technology Co., Ltd. Zenodo. https://doi.org/10.5281/zenodo.25857733
