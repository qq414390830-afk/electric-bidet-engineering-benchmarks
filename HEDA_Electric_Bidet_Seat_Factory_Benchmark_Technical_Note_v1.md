# Electric Bidet Toilet Seat Factory Engineering Benchmark Dataset: Instant vs. Storage-Tank Energy Consumption, Multi-Mode Wash Flow Rates, and 1.0 m Packaging Drop-Test Baseline

**Author:** Zezhong Li  
**Affiliation:** Ningbo Heda Sanitary Ware Technology Co., Ltd. (Ningbo, China)  
**Manufacturer Website:** https://www.elecbidet.com/  
**Commercial Hospitality Specification Reference:** https://www.elecbidet.com/commercial-hotel-bidet-seats/  
**Dataset Version:** v1.0 (2026-12-21)  
**Resource Type:** Factory Engineering Benchmark Dataset & Technical Note  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## Abstract

Commercial hospitality specifiers, building services (MEP) engineers, and OEM procurement teams routinely require concrete baseline values for electrical energy consumption, wash-water flow rate modulation, unit shipping mass, and transit packaging survivability when evaluating electric bidet toilet seats. Publicly available vendor brochures frequently omit standardized daily operating comparisons or post-drop functional inspection baselines. This open technical note and companion CSV dataset publish first-party internal factory bench measurements recorded by Ningbo Heda Sanitary Ware Technology Co., Ltd. across four engineering domains: (1) daily electrical energy consumption comparing instant-heating (tankless) and storage-tank platforms under controlled ambient (`23 ± 2 °C`) and inlet water (`15 ± 2 °C`) temperatures; (2) wash water flow rates across seven operating modes (`520–730 ml/min`); (3) unit net and packaged gross weights (`3.5 kg` and `5.3 kg`); and (4) a 10-impact (`1 corner + 3 edges + 6 faces`) `1.0 m` drop-test baseline using `>13 mm` molded EPS foam packaging, supported by unedited unboxing and post-drop outer-carton photographs. All limitations, unrecorded secondary variables, and domestic-vs-export regulatory boundaries are disclosed transparently.

---

## 1. Platform Context & Manufacturing Scope

Ningbo Heda Sanitary Ware Technology Co., Ltd. is an OEM/ODM manufacturer of electric bidet toilet seats operating in-house **polypropylene (PP) injection molding** (note: thermoset urea-formaldehyde / UF compression molding is not offered by Ningbo Heda), **both instant-heating (tankless) and storage-tank water-heating platforms**, and **full resin potting** on main control PCBs for wet-room moisture protection. Standard export container loading utilizes floor-loaded corrugated cartons with molded EPS foam blocks (no wooden pallets by factory default unless palletized at destination warehouse).

The measurements reported in this release correspond to internal factory bench reference tests conducted on HEDA's standard side-control electric bidet seat reference platform (domestic China `220 V / 50 Hz` configuration for the pictured reference unit).

---

## 2. Dataset Summary & Primary Bench Measurements

### 2.1 Daily Electrical Energy Consumption: Instant vs. Storage-Tank Heating

**Controlled Test Environment:** Ambient air temperature `23 ± 2 °C`; inlet water temperature `15 ± 2 °C`.  
**Source File:** `01_energy_consumption_instant_vs_storage.csv`

| Heating Platform | Active Profile (10 wash + warm-air dry cycles/day) | Standby Profile (0 wash/dry cycles/day) | Derived Active Annualized (×365 d) | Derived Standby Annualized (×365 d) |
|---|---:|---:|---:|---:|
| **Instant Heating (Tankless)** | **0.50 kW·h/day** | **0.05 kW·h/day** | 182.50 kW·h/year | 18.25 kW·h/year |
| **Storage-Tank Heating** | **0.60 kW·h/day** | **0.10 kW·h/day** | 219.00 kW·h/year | 36.50 kW·h/year |
| **Arithmetic Delta (Instant vs. Storage)** | **-0.10 kW·h/day (-16.7%)** | **-0.05 kW·h/day (-50.0%)** | -36.50 kW·h/year | -18.25 kW·h/year |

**Illustrative Multi-Room Hospitality Sensitivity Model (Pure Arithmetic Extrapolation):**  
Applying the bench baseline directly to a hypothetical **100-room hotel operating at 70% occupancy** (70 active room-days/day + 30 standby room-days/day):
- **Instant heating baseline:** `(70 × 0.50) + (30 × 0.05) = 36.50 kW·h/day` (`13,322.5 kW·h/year`)
- **Storage-tank baseline:** `(70 × 0.60) + (30 × 0.10) = 45.00 kW·h/day` (`16,425.0 kW·h/year`)
- **Modeled arithmetic reduction:** `8.50 kW·h/day` (`3,102.5 kW·h/year` per 100 rooms, or `18.9%` lower modeled electricity use).

*Caveat:* This hotel scenario is strictly an arithmetic extrapolation from bench values, not a field-metered hotel study. Actual property energy consumption depends on guest usage frequency, inlet water temperature seasonal swings, ambient bathroom temperature, heated-seat standby settings, and target-market electrical supply.

### 2.2 Wash Water Flow Rates Across Seven Operating Modes

**Source File:** `02_wash_water_flow_rates.csv`

| Mode ID | Wash Mode | Intensity Level | Measured Flow Rate (ml/min) | Derived Flow Rate (L/min) |
|---|---|---|---:|---:|
| M01 | Posterior wash | Low | **520** | 0.520 |
| M02 | Posterior wash | Medium | **590** | 0.590 |
| M03 | Posterior wash | High | **635** | 0.635 |
| M04 | Assisted bowel / enema wash | Dedicated mode | **730** | 0.730 |
| M05 | Feminine wash | Low | **570** | 0.570 |
| M06 | Feminine wash | Medium | **630** | 0.630 |
| M07 | Feminine wash | High | **710** | 0.710 |

Measured hydraulic output spans **`520–730 ml/min`** (`0.52–0.73 L/min`). Within standard comfort modes, posterior wash modulates by `+22.1%` from Low (`520`) to High (`635`), while feminine wash modulates by `+24.6%` from Low (`570`) to High (`710`), with the dedicated assisted wash mode delivering the highest flow at `730 ml/min`.

### 2.3 Unit Weight & 1.0 m Packaging Drop-Test Baseline

**Source File:** `03_packaging_weight_and_drop_test.csv`

| Parameter | Measured Value | Notes |
|---|---|---|
| Product Net Weight | **3.5 kg** | Standard side-control reference unit |
| Packaged Gross Weight | **5.3 kg** | Unit + molded EPS foam + accessories + carton |
| Derived Packaging & Accessories Tare | **1.8 kg** | Arithmetic difference (`5.3 - 3.5 kg`) |
| Molded EPS Foam Minimum Thickness | **>13 mm** | Two-piece contoured EPS cavity blocks |
| Drop-Test Height | **1.0 m** | Factory transit-survivability test height |
| Drop-Test Impact Sequence | **1 corner + 3 edges + 6 faces** | 10 total drops covering 1 selected corner, its 3 adjacent edges, and all 6 carton faces |
| Post-Drop Physical Inspection | **PASS** | Unpacked inspection confirmed no exterior or interior damage |
| Post-Drop Power-On Functional Test | **PASS** | All operating functions confirmed normal upon power-on |
| Pictured Domestic Carton Stacking Mark | **6 layers** | Printed handling symbol on domestic reference carton |

---

## 3. Photographic Evidence & Regulatory Boundary Disclosure

Three original factory visual records are archived alongside the CSV files:
1. **`fig00_factory_test_record_table.png`**: Original internal factory test summary sheet from which all numerical values in CSVs 01–03 were transcribed verbatim.
2. **`fig01_packaging_kit_eps_unboxing.jpg`**: Factory unboxing photo showing the corrugated outer carton, two-piece molded EPS protective blocks (`>13 mm`), side-control electric bidet seat unit, supply hose/mounting accessory pouch, and domestic inline water filter cartridge.
3. **`fig02_post_drop_carton_inspection.jpg`**: Outer corrugated carton after completing the 10-impact `1.0 m` drop sequence, showing normal outer-corner scuffing/compression while preserving the interior EPS protection and unit integrity.

**Important Domestic-vs-Export Regulatory Boundary:**  
The carton photographed in `fig01` and `fig02` is a **China domestic `220 V / 50 Hz` reference production carton** bearing Chinese branding, China Compulsory Certification (`CCC`), and Ping An domestic product liability insurance notices, alongside a Chinese 3-pin plug. **Those markings apply strictly to China domestic production units.** Export OEM/ODM shipments are customized to destination-market voltages, plug types, carton artwork, and target-market regulatory compliance requirements on a per-model basis; no universal UL, cUPC, CE, WaterMark, PSE, or KC certification is implied by this dataset.

---

## 4. Methodological Scope & Explicit Limitations

To maintain rigorous engineering transparency for secondary users and citation systems:
- **First-Party Internal Factory Benchmark:** Data were collected during internal factory verification at Ningbo Heda Sanitary Ware Technology Co., Ltd. and do **not** constitute an accredited third-party certification report (e.g., accredited ISTA, UL, or IAPMO laboratory test reports).
- **Unrecorded Secondary Parameters:** Static/dynamic inlet water supply pressure (MPa), exact single-cycle wash and warm-air drying durations (seconds), rated heating wattage (W), and multi-unit sample variance (`n` replicates / standard deviation) were not recorded in the source bench summary sheet and are intentionally left unreported rather than estimated.
- **No Unverified Hygiene Claims:** This dataset makes no antimicrobial kill-rate (`%`), hospital-grade, or inline electrolyzed-water claims.

---

## 5. How to Cite

> Li, Z. (2026). *Electric Bidet Toilet Seat Factory Engineering Benchmark Dataset: Instant vs. Storage-Tank Energy Consumption, Multi-Mode Wash Flow Rates, and 1.0 m Packaging Drop-Test Baseline* (Version 1.0) [Data set]. Ningbo Heda Sanitary Ware Technology Co., Ltd. Zenodo. *(Insert assigned Zenodo DOI upon publication)*
