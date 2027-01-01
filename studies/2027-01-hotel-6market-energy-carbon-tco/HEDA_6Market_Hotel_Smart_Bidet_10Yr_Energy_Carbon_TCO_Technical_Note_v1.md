# Six-Market Commercial Hotel Smart Bidet and Electric Bidet Toilet Seat 10-Year Electricity Cost and Grid-Carbon TCO Scenario Dataset: Instant (Tankless) vs. Storage-Tank Heating Across US, EU, UK, Japan, South Korea, and Australia (Version 1.0)

**Author:** Zezhong Li  
**Affiliation:** Ningbo Heda Sanitary Ware Technology Co., Ltd. (HEDA / Elecbidet), Yuyao, Ningbo, Zhejiang, China  
**Derived From Primary Bench Dataset:** https://doi.org/10.5281/zenodo.25475968  
**Hospitality & OEM Engineering Reference:** https://www.elecbidet.com/commercial-hotel-bidet-seats/ · https://www.elecbidet.com/smart-bidet-oem-factory/  
**Release Date:** 2027-01-01  
**Resource Type:** Open Scenario Dataset & Engineering Technical Note (Version 1.0)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## Abstract

Hospitality asset owners, MEP consulting engineers, and private-label procurement teams comparing **instant (tankless)** and **storage-tank** Smart Bidet and electric bidet toilet seat platforms across international hotel portfolios face a persistent evidence gap: published tariff and grid-carbon assessments rarely pair reproducible bench-level electricity measurements with primary government commercial utility statistics. Building directly on the open first-party factory engineering benchmark dataset (`isDerivedFrom` https://doi.org/10.5281/zenodo.25475968), this study constructs a deterministic 10-year total cost of ownership (TCO) electricity and Scope 2 grid-carbon scenario matrix spanning **six major hospitality markets—the United States (US), European Union (EU-27, with Germany as an explicit commercial sub-benchmark), United Kingdom (UK), Japan (JP), South Korea (KR), and Australia (AU)**. Across 448 structured scenarios (`7` market benchmarks × `4` annual occupancy tiers `[50%, 65%, 75%, 85%]` × `4` occupied-day usage frequencies `[2, 4, 6, 10 cycles/day]` × `4` room fleet sizes `[50, 100, 200, 500 rooms]`), all calculations are generated deterministically by a zero-dependency Python 3 script (`reproduce_hotel_tco_model.py`) with 10-year undiscounted and 5% real Present Value (PV) outputs alongside a first-principles seasonal inlet-water thermodynamic boundary ($Q = m c_p \Delta T$). A core operational finding is the sharp **cost-versus-carbon decoupling** across markets: under the 100-room, 75%-occupancy, 6-cycles/day reference scenario (`26,462.5 kW·h` saved over 10 years, `-22.31%`), the UK exhibits the largest 10-year undiscounted electricity cost reduction (**USD 9,812.74**; GBP 7,722.26) alongside the smallest grid-carbon reduction (**3.47 t CO2e**), whereas Australia registers the highest avoided grid emissions (**15.61 t CO2e**) and second-highest cost delta (**USD 7,052.93**; AUD 10,880.90), followed in carbon impact by Japan (**11.19 t CO2**) and South Korea (**11.04 t CO2e**).

---

## 1. Hardware Bench Anchors & Scenario Interpolation Methodology

### 1.1 Fixed Measured Hardware Inputs (Unchanged from Zenodo `10.5281/zenodo.25475968`)

All device-level electricity baselines are locked strictly to the two first-party internal factory bench anchors published by Ningbo Heda Sanitary Ware Technology Co., Ltd. on its standard side-control electric bidet seat reference platform under controlled workshop conditions (`23 ± 2 °C` ambient air, `15 ± 2 °C` cold inlet water):

| Bench Anchor | Daily Usage Profile | Instant (Tankless) | Storage-Tank | Daily Delta (Instant vs. Storage) |
|---|---|---:|---:|---:|
| **Anchor A** | Vacant room / pure standby (`0` wash+dry cycles/day) | **0.05 kW·h/day** | **0.10 kW·h/day** | **-0.05 kW·h/day (-50.0%)** |
| **Anchor B** | High-usage occupied room (`10` wash+dry cycles/day) | **0.50 kW·h/day** | **0.60 kW·h/day** | **-0.10 kW·h/day (-16.7%)** |

### 1.2 Piecewise-Linear Scenario Interpolation & Financial Discounting

Because commercial hotel occupancy and per-room daily usage vary substantially below 10 cycles/day, intermediate occupied-day frequencies ($c \in \{2, 4, 6\}$ wash+dry cycles/day) are modeled explicitly as a **piecewise-linear scenario interpolation** between measured Anchors A (`c = 0`) and B (`c = 10`):

$$E_{\text{occ}}(c) = E_0 + \frac{c}{10}\,(E_{10} - E_0)$$

Annual fleet electricity consumption for $N \in \{50, 100, 200, 500\}$ rooms at occupancy rate $\theta \in \{0.50, 0.65, 0.75, 0.85\}$ over 365 days/year is:

$$E_{\text{fleet,1yr}} = 365 \cdot N \cdot \left[\theta \cdot E_{\text{occ}}(c) + (1 - \theta) \cdot E_0\right]$$

Ten-year Present Value (PV) electricity cost deltas apply a `5%` real annual discount rate (end-of-year cash-flow convention; exact annuity factor $\text{PVAF}_{10,5\%} = \sum_{t=1}^{10} 1.05^{-t} = 7.72173493$).

> **Mandatory Methodological Disclosure:** Intermediate cycle frequencies (`2`, `4`, and `6` cycles/day) and multi-room 10-year totals are **deterministic scenario interpolations** derived mathematically from the two bench anchors in `10.5281/zenodo.25475968`. They do **not** represent new multi-point workshop measurements, do **not** fabricate single-cycle wash duration, rated wattage, or replicate sample sizes, and do **not** constitute a guarantee of actual hotel utility-bill savings (which depend on seasonal inlet water temperature, bathroom HVAC setpoints, guest occupancy mix, and eco-standby settings).

---

## 2. Official Six-Market Commercial Electricity Tariffs, Grid Factors & FX Provenance

All foreign-currency conversions use the official **European Central Bank (ECB) Euro Foreign Exchange Reference Rates** dated **`2026-12-31`** (`https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml`: `1 EUR = 1.0585 USD = 0.83300 GBP = 172.11 JPY = 1406.06 KRW = 1.6330 AUD`). Full source tables, tax/levy boundaries, and direct official government URLs are archived in `01_official_6market_commercial_tariffs_and_grid_factors.csv`.

| Market (Code) | Commercial Tariff (Local) | Tariff (USD/kWh) | Official Tariff Source & Period | Grid EF (kg CO2e/kWh) | Official Grid Carbon Source & Period |
|---|---:|---:|---|---:|---|
| **United States** (`US`) | 0.1407 USD/kWh | $0.1407/kWh | U.S. Energy Information Administration (EIA) (2026 YTD (Jan-Oct 2026)) | 0.3497 | U.S. Environmental Protection Agency (EPA) (2023 grid year (published June 2025)) |
| **European Union (EU-27)** (`EU27`) | 0.1800 EUR/kWh | $0.1905/kWh | Eurostat (European Commission) (2026-S1 (updated 2026-10-19)) | 0.1834 | European Environment Agency (EEA) (2024 (2023 comparator: 205.7-210 g CO2e/kWh; 2025 preliminary ~3% lower)) |
| **Germany (EU Commercial Sub-Benchmark)** (`DE`) | 0.2058 EUR/kWh | $0.2178/kWh | Eurostat (European Commission) (2026-S1 (updated 2026-10-19)) | 0.3011 | European Environment Agency (EEA) (2024 (2023 comparator: 329 g CO2e/kWh)) |
| **United Kingdom** (`UK`) | 0.2918 GBP/kWh | $0.3708/kWh | UK Department for Energy Security and Net Zero (DESNZ) (Q3 2026 (provisional, table_341.xlsx)) | 0.1310 | UK Department for Energy Security and Net Zero (DESNZ) (2026 edition (published June 2026)) |
| **Japan** (`JP`) | 24.34 JPY/kWh | $0.1497/kWh | Ministry of Economy, Trade and Industry (METI) — EGC & ANRE (FY2025 base unit price + FY2026 FIT surcharge (May 2026-Apr 2027)) | 0.4230 | Ministry of the Environment (MOE) & METI (SHK System) (FY2024 actuals (for FY2025/R8 reporting, updated 2026-08-03)) |
| **South Korea** (`KR`) | 172.69 KRW/kWh | $0.1300/kWh | Korea Electric Power Corporation (KEPCO) / KPX EPSIS (Full-Year 2025 (2024 confirmed comparator: 173.0 KRW/kWh)) | 0.4173 | Greenhouse Gas Inventory and Research Center of Korea (GIR) / Ministry of Environment (2023 grid year (announced December 2025; annual update cycle)) |
| **Australia** (`AU`) | 0.4112 AUD/kWh | $0.2665/kWh | Australian Energy Regulator (AER) (FY2026-27 (effective 1 July 2026 to 30 June 2027)) | 0.5900 | Australian Government Department of Climate Change, Energy, the Environment and Water (DCCEEW) (2026 edition (2026-27 reporting cycle; 2025 comparator: 0.62 kg CO2-e/kWh)) |

**Key Tax & Boundary Clarifications (Auditable in CSV 01):**
- **United States (`US`):** EIA *Electric Power Monthly* Table 5.6.B (2026 YTD Jan–Oct, Commercial U.S. Total `14.07 ¢/kWh`, all-in average commercial retail revenue/kWh); EPA eGRID2023 Table 1 U.S. Total Output Emission Rate (`770.884 lb CO2e/MWh × 0.45359237 / 1000 = 0.349667 kg CO2e/kWh`, excluding 4.2% grid gross loss).
- **EU-27 & Germany (`EU27`, `DE`):** Eurostat `nrg_pc_205` Band IC (`500–1,999 MWh/yr`), `2026-S1`, `X_VAT` (excluding recoverable VAT/taxes, including non-recoverable levies); EEA 2024 gross electricity generation GHG intensity (`183.4` and `301.06 g CO2e/kWh`).
- **United Kingdom (`UK`):** DESNZ *Quarterly Energy Prices* Table 3.4.2 (`table_341.xlsx`), Q3 2026 Small/Medium band (`500–1,999 MWh/yr`, aligned 1:1 with Eurostat Band IC, `29.1819 p/kWh`, incl. Climate Change Levy, excl. recoverable VAT; Medium band `2,000–19,999 MWh` = `24.91 p/kWh`); DESNZ 2026 GHG Conversion Factors v1.2 Scope 2 electricity generated (`0.13096 kg CO2e/kWh`, excl. Scope 3 T&D `0.01299`).
- **Japan (`JP`):** METI/EGC *Electricity Trading Report* FY2025 High-Voltage commercial average (`20.54 JPY/kWh`, excl. consumption tax & FIT) plus mandatory ANRE FY2026 statutory FIT surcharge (`4.18 JPY/kWh` incl. 10% tax → `3.80 JPY/kWh` ex-tax) = **`24.34 JPY/kWh`** excl. recoverable 10% consumption tax; MOE/METI SHK FY2024 actuals (`r08_denki_coefficient_rev4.xlsx`, Row 1504 national average = `0.000423 t-CO2/kWh`, CO2 basis).
- **South Korea (`KR`):** KEPCO/KPX EPSIS 2025 full-year General Service (`일반용`) average sales unit price (`172.69 KRW/kWh`, excl. recoverable 10% VAT and 3.7% Electric Power Industry Basis Fund; including the 3.7% fund yields `179.08 KRW/kWh` ex-VAT); GIR 2023 grid year national consumption-end factor (`0.4173 tCO2eq/MWh`, announced Dec 2025).
- **Australia (`AU`):** AER *Default Market Offer (DMO) 2026–27 Final Determination* Ausgrid NSW Small Business standing-offer benchmark (`AUD 4,523 / 10,000 kWh` incl. 10% GST → **`AUD 0.411182/kWh`** excl. recoverable GST; note large-hotel negotiated C&I tariffs may be lower); DCCEEW *National Greenhouse Accounts Factors 2026* Table 1 National Average Scope 2 (`0.59 kg CO2-e/kWh`, excl. Scope 3 T&D; NSW/ACT = `0.60`, QLD = `0.65`, VIC = `0.74`).

---

## 3. Ten-Year Commercial Hotel Electricity Cost & Carbon Results

### 3.1 Reference 100-Room Hotel Benchmark (75% Annual Occupancy)

Under 75% annual occupancy across 100 guest rooms, choosing instant (tankless) over storage-tank heating reduces modeled 10-year electricity consumption by **`26,462.50 kW·h` (`-22.31%`)** at **6 cycles/day** (interpolated mid-high commercial baseline) and **`31,937.50 kW·h` (`-18.42%`)** at **10 cycles/day** (direct measured Anchor B ceiling).

| Market | 6 cyc/d Local (10-yr Undisc.) | 6 cyc/d USD (10-yr Undisc.) | 6 cyc/d USD (10-yr PV@5%) | 6 cyc/d Avoided CO2e | 10 cyc/d USD (Anchor B Undisc.) | 10 cyc/d Avoided CO2e |
|---|---:|---:|---:|---:|---:|---:|
| **United States** | 3,723 USD | **$3,723.27** | $2,875.01 | **9.25 t** | $4,493.61 | 11.17 t |
| **European Union (EU-27)** | 4,763 EUR | **$5,041.90** | $3,893.22 | **4.85 t** | $6,085.05 | 5.86 t |
| **Germany (EU Commercial Sub-Benchmark)** | 5,446 EUR | **$5,764.57** | $4,451.25 | **7.97 t** | $6,957.24 | 9.62 t |
| **United Kingdom** | 7,722 GBP | **$9,812.74** | $7,577.14 | **3.47 t** | $11,842.96 | 4.18 t |
| **Japan** | 644,097 JPY | **$3,961.29** | $3,058.80 | **11.19 t** | $4,780.86 | 13.51 t |
| **South Korea** | 4,569,809 KRW | **$3,440.21** | $2,656.44 | **11.04 t** | $4,151.98 | 13.33 t |
| **Australia** | 10,881 AUD | **$7,052.93** | $5,446.08 | **15.61 t** | $8,512.15 | 18.84 t |

![Six-Market 100-Room 10-Year Electricity Cost Delta](fig01_6market_100room_10yr_electricity_cost_delta.png)

![Six-Market 100-Room 10-Year Grid-Carbon Delta and Decoupling](fig02_6market_100room_10yr_carbon_delta.png)

### 3.2 Cost-vs-Carbon Decoupling & Portfolio Scaling (`50` to `500` Rooms)

Two structural operational insights stand out across the 448-row matrix (`02_hotel_smart_bidet_10yr_tco_scenario_matrix.csv`):

1. **Tariff-Carbon Decoupling:** In the **United Kingdom**, rapid grid decarbonization (`0.13096 kg CO2e/kWh`) combined with high commercial electricity rates (`29.18 p/kWh`) makes instant-heating selection primarily an **OpEx financial decision** (`USD 9,813` undiscounted / `USD 7,577` PV@5% per 100 rooms at 6 cycles/day, vs. `3.47 t CO2e`). Conversely, **Australia** (`0.59 kg CO2-e/kWh`, `USD 7,053` and `15.61 t CO2e`) combines strong financial and Scope 2 carbon returns, while **Japan** (`11.19 t CO2`) and **South Korea** (`11.04 t CO2e`) deliver disproportionately high carbon reductions relative to moderate commercial tariffs.
2. **Standby Dominance at Lower Occupancy:** Because tankless heating cuts pure standby draw by `50.0%` (`0.05` vs. `0.10 kW·h/day`) compared to `16.7%` at 10 cycles/day, the *percentage* electricity reduction grows when hotels experience seasonal off-peak vacancy: at 6 occupied-day cycles, percentage reduction increases from **`20.89%`** at 85% occupancy (`27,557.5 kW·h` saved per 100 rooms over 10 yr) to **`26.67%`** at 50% occupancy (`23,725.0 kW·h` saved).
3. **Fleet Scaling from 50-Room Pilot Retrofit to 500-Room Property (75% Occ., 6 Cycles/Day):**

| Fleet Size | 10-Yr Saved (kW·h) | US (USD / CO2e) | UK (USD / CO2e) | Japan (USD / CO2) | Australia (USD / CO2e) |
|---|---:|---:|---:|---:|---:|
| **50 rooms** | 13,231.2 kWh | $1,862 / 4.63 t | $4,906 / 1.73 t | $1,981 / 5.60 t | $3,526 / 7.81 t |
| **100 rooms** | 26,462.5 kWh | $3,723 / 9.25 t | $9,813 / 3.47 t | $3,961 / 11.19 t | $7,053 / 15.61 t |
| **200 rooms** | 52,925.0 kWh | $7,447 / 18.51 t | $19,625 / 6.93 t | $7,923 / 22.39 t | $14,106 / 31.23 t |
| **500 rooms** | 132,312.5 kWh | $18,616 / 46.27 t | $49,064 / 17.33 t | $19,806 / 55.97 t | $35,265 / 78.06 t |

---

## 4. Seasonal Inlet Water Temperature Thermodynamic Boundary ($Q = m c_p \Delta T$)

All bench anchors in `10.5281/zenodo.25475968` were measured at `15 ± 2 °C` cold inlet water. Because municipal supply water ranges from `~5 °C` in cold northern winters to `~25–28 °C` in subtropical/tropical coastal hotels, `03_seasonal_inlet_water_temp_thermodynamic_sensitivity.csv` provides a **strictly theoretical first-principles sensible-heat boundary** ($Q = m c_p \Delta T$, with $c_p = 4.184\text{ kJ/(kg·K)}$, $\rho \approx 1.0\text{ kg/L}$, target wash temperature $T_{\text{target}} = 37.0\text{ °C}$).

Table below shows the illustrative **`m = 0.50 kg/cycle`** slice (full CSV includes `0.30`, `0.50`, and `0.70 kg/cycle` parametric inputs — **explicitly NOT claimed as a fixed factory wash duration**, since v1.0 did not log wash cycle seconds):

| Inlet Water Temp | $\Delta T$ (to 37 °C) | Ideal Sensible Heat | Ideal Electric ($\eta=1.00$) | Practical Electric ($\eta=0.95$) | Thermal Load Shift vs. 15 °C | Illustrative 10-Cycle Shift |
|---:|---:|---:|---:|---:|---:|---:|
| 5.0 °C | 32.0 K | 66.944 kJ | 0.018596 kWh | 0.019574 kWh | 45.45% | 0.05811 kWh/day |
| 10.0 °C | 27.0 K | 56.484 kJ | 0.015690 kWh | 0.016516 kWh | 22.73% | 0.02906 kWh/day |
| 15.0 °C | 22.0 K | 46.024 kJ | 0.012784 kWh | 0.013457 kWh | 0.00% | 0.00000 kWh/day |
| 20.0 °C | 17.0 K | 35.564 kJ | 0.009879 kWh | 0.010399 kWh | -22.73% | -0.02906 kWh/day |
| 25.0 °C | 12.0 K | 25.104 kJ | 0.006973 kWh | 0.007340 kWh | -45.45% | -0.05811 kWh/day |
| 28.0 °C | 9.0 K | 18.828 kJ | 0.005230 kWh | 0.005505 kWh | -59.09% | -0.07554 kWh/day |

**Engineering Implication:** Cold winter water (`5 °C`) raises active wash sensible heating energy by **`+45.5%`** relative to the `15 °C` bench baseline for *both* instant and storage-tank units. Conversely, warm subtropical/tropical inlet water (`25–28 °C`) reduces active wash heating demand by **`-45.5%` to `-59.1%`**, meaning fixed storage-tank thermal standby losses represent a substantially larger fraction of total daily electricity draw in warm-climate resorts.

---

## 5. Manufacturing Context, 50-Room Pilot Scope & Explicit Limitations

### 5.1 Objective Manufacturer & Pilot Fleet Context

This dataset is published by **Ningbo Heda Sanitary Ware Technology Co., Ltd. (HEDA / Elecbidet)**, an OEM/ODM electric bidet toilet seat manufacturer located in Yuyao, Ningbo, Zhejiang, China. To ensure neutral technical alignment with hospitality engineering procurement:
- **Dual Heating Platforms & Shell Process:** Ningbo Heda manufactures **both instant-heating (tankless) and storage-tank** Smart Bidet platforms using in-house **polypropylene (PP) injection molding** (thermoset UF/Duroplast compression molding is not offered by HEDA) and applies **full resin potting (`IPX4` splash-resistant waterproof protection)** on main control PCBs.
- **Operating Water Pressure Specification:** Across HEDA's Series 1, Series 2 (220), and Series 3 (330) factory installation manuals, direct-feed cold-water operating pressure is rated at **`0.08–0.8 MPa (0.8–8.0 bar)`** (an external booster pump is recommended for low-head gravity tanks below `0.08 MPa`). Note that dynamic inlet pressure was *not* recorded in the `10.5281/zenodo.25475968` v1.0 bench test sheet and is kept strictly distinct from the product manual rating.
- **50-Room Pilot Retrofit Alignment:** The `50-room` starting fleet tier in CSV 02 aligns operationally with single-floor or wing-level hotel renovation pilots and HEDA's standard existing-platform OEM/private-label pilot minimum order quantity (**`MOQ 50 units`**, supporting laser logo marking, custom retail/project cartons, and destination-specific voltage/plug confirmation per quoted SKU).

### 5.2 Explicit Methodological Boundaries & Non-Fabrication Statement

1. **No Field Metering or Utility Savings Guarantee:** Modeled TCO figures are deterministic scenario calculations anchored to first-party internal factory bench data (`10.5281/zenodo.25475968`) and static 2025/2026 government electricity/carbon statistics. They are **not** third-party accredited laboratory certifications and do **not** guarantee real-world hotel utility bill reductions.
2. **Static Tariffs & Grid Factors Over 10 Years:** The 10-year horizon holds real commercial electricity prices and grid carbon intensities constant at latest published 2025/2026 levels (sensitivity to future tariff escalation or further grid decarbonization can be evaluated directly by editing `MARKETS` in `reproduce_hotel_tco_model.py`).
3. **Excluded Lifecycle & CapEx Components:** This dataset isolates operational electricity cost and Scope 2 grid-carbon differentials; hardware CapEx differential between instant and storage-tank SKUs, destination electrical/plumbing installation labor, Scope 3 T&D losses, and end-of-life disposal are excluded from the numeric matrix and should be paired with project-specific SKU quotes.
4. **No Unverified Environmental or Hygiene Claims:** This study makes no claims regarding potable water savings, toilet-paper offset, LEED/green-building certification credits, antimicrobial kill percentages, or inline electrolyzed water (not offered by HEDA).

---

## 6. Reproducibility & Citation

All three CSV files and summary metrics can be reproduced bit-for-bit using standard Python 3 (zero external libraries):

```bash
python reproduce_hotel_tco_model.py
```

**Suggested Citation (APA):**
> Li, Z. (2027). *Six-Market Commercial Hotel Smart Bidet and Electric Bidet Toilet Seat 10-Year Electricity Cost and Grid-Carbon TCO Scenario Dataset: Instant (Tankless) vs. Storage-Tank Heating Across US, EU, UK, Japan, South Korea, and Australia* (Version 1.0) [Dataset]. Ningbo Heda Sanitary Ware Technology Co., Ltd. Zenodo. *(Insert assigned Zenodo DOI upon publication; derived from https://doi.org/10.5281/zenodo.25475968)*
