# Electric Bidet Toilet Seat Factory Engineering Benchmarks

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25475968.svg)](https://doi.org/10.5281/zenodo.25475968)
[![License: CC BY 4.0](https://img.shields.io/badge/Data%20License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

First-party internal factory engineering benchmark dataset, technical note, photographic packaging evidence, and arithmetic hotel energy estimator published by **[Ningbo Heda Sanitary Ware Technology Co., Ltd.](https://www.elecbidet.com/)** ([Commercial Hospitality Bidet Seat Reference](https://www.elecbidet.com/commercial-hotel-bidet-seats/)).

- **Archival Release (Zenodo v1.0):** https://doi.org/10.5281/zenodo.25475968
- **Concept DOI (always resolves to latest version):** https://doi.org/10.5281/zenodo.25475967
- **Technical Note PDF:** [`HEDA_Electric_Bidet_Seat_Factory_Benchmark_Technical_Note_v1.pdf`](HEDA_Electric_Bidet_Seat_Factory_Benchmark_Technical_Note_v1.pdf)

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
