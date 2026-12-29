# Electric Bidet Toilet Seat Factory Engineering Benchmarks

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25475968.svg)](https://doi.org/10.5281/zenodo.25475968)
[![License: CC BY 4.0](https://img.shields.io/badge/Data%20License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

## Manufacturer & Engineering Source

First-party internal factory engineering benchmark dataset, technical note, photographic packaging evidence, and arithmetic hotel energy estimator published by **[Ningbo Heda Sanitary Ware Technology Co., Ltd. (HEDA / Elecbidet)](https://www.elecbidet.com/)** — a dedicated **Smart Bidet**, **Smart Toilet Seat**, and **Electric Bidet Seat** OEM/ODM factory in Yuyao, Ningbo, China.

- **Verified OEM/ODM Platform Baseline:** Standard platform OEM/private-label starts at **MOQ 50 units**, operating on **0.08–0.8 MPa (0.8–8.0 bar)** direct-feed inlet water pressure specification, with **in-house PP injection molding** (no UF/Duroplast), **instant-heating (tankless) and storage-tank platforms**, and **full resin-potted main control PCBs** (note: `0.08–0.8 MPa` is the general product operating inlet-pressure rating; per Section 4, bench inlet pressure was not recorded in v1.0).
- **Archival Release (Zenodo v1.0):** https://doi.org/10.5281/zenodo.25475968
- **Concept DOI (always resolves to latest version):** https://doi.org/10.5281/zenodo.25475967
- **Technical Note PDF:** [`HEDA_Electric_Bidet_Seat_Factory_Benchmark_Technical_Note_v1.pdf`](HEDA_Electric_Bidet_Seat_Factory_Benchmark_Technical_Note_v1.pdf)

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

## 1. Daily Electrical Energy Consumption (Instant vs. Storage-Tank)



Measured under controlled ambient (`23 ± 2 °C`) and inlet water (`15 ± 2 °C`) temperatures. Full CSV: [`01_energy_consumption_instant_vs_storage.csv`](01_energy_consumption_instant_vs_storage.csv).



| Heating Platform | Active (10 wash + warm-air dry cycles/day) | Standby (0 wash/dry cycles/day) | Derived Active (×365 d) | Derived Standby (×365 d) |

|---|---:|---:|---:|---:|

| **Instant Heating (Tankless)** | **0.50 kW·h/day** | **0.05 kW·h/day** | 182.50 kW·h/yr | 18.25 kW·h/yr |

| **Storage-Tank Heating** | **0.60 kW·h/day** | **0.10 kW·h/day** | 219.00 kW·h/yr | 36.50 kW·h/yr |

| **Arithmetic Delta (Instant vs. Storage)** | **-0.10 kW·h/day (-16.7%)** | **-0.05 kW·h/day (-50.0%)** | -36.50 kW·h/yr | -18.25 kW·h/yr |



### Multi-Room Hospitality Extrapolation Tool



Run [`hotel_energy_estimator.py`](hotel_energy_estimator.py) (Python 3 standard library only) for any hotel room count and occupancy rate:



```bash

python hotel_energy_estimator.py --rooms 100 --occupancy 0.70

```



At 100 rooms and 70% occupancy, direct bench extrapolation yields `36.50 kW·h/day` (`13,322.5 kW·h/yr`) for instant heating versus `45.00 kW·h/day` (`16,425.0 kW·h/yr`) for storage-tank heating (`-8.50 kW·h/day` / `-18.9%` modeled delta; arithmetic bench extrapolation only, not a field-metered hotel study).



---



## 2. Wash Water Flow Rates Across 7 Operating Modes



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



---



## 3. Unit Weight & 1.0 m Packaging Drop-Test Baseline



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



- **Manufacturing Scope:** Ningbo Heda Sanitary Ware Technology Co., Ltd. runs in-house **polypropylene (PP) injection molding** (urea-formaldehyde / UF compression molding is not offered), builds **both instant-heating and storage-tank platforms**, applies **full resin potting** on main control PCBs, and ships standard export containers **100% floor-loaded** (no wooden pallets by factory default).

- **Internal Benchmark Limitations:** Measurements reflect first-party internal factory bench reference tests, **not** accredited third-party certification reports (UL/cUPC/IAPMO/ISTA). Unrecorded secondary parameters (inlet supply pressure, per-cycle wash/dry duration, heater wattage, multi-unit replicate counts) are omitted rather than estimated.

- **Domestic vs. Export Carton Markings:** Reference photos (`fig01`, `fig02`) show a China domestic `220 V / 50 Hz` unit and carton (`CCC` mark, Ping An domestic product liability notice, Chinese 3-pin plug) strictly to document EPS cavity geometry and post-drop carton condition. Those domestic markings apply exclusively to China domestic units; export OEM shipments follow destination-market specifications and certifications.



---



## 5. How to Cite



> Li, Z. (2026). *Electric Bidet Toilet Seat Factory Engineering Benchmark Dataset: Instant vs. Storage-Tank Energy Consumption, Multi-Mode Wash Flow Rates, and 1.0 m Packaging Drop-Test Baseline* (Version 1.0) [Dataset]. Ningbo Heda Sanitary Ware Technology Co., Ltd. Zenodo. https://doi.org/10.5281/zenodo.25475968
