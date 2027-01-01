#!/usr/bin/env python3
"""
Deterministic reproducibility script for:
Six-Market Commercial Hotel Smart Bidet and Electric Bidet Toilet Seat
10-Year Electricity Cost and Grid-Carbon TCO Scenario Dataset (Version 1.0)

Zero third-party dependencies (Python 3.9+ standard library only).
Generates:
  1. 01_official_6market_commercial_tariffs_and_grid_factors.csv
  2. 02_hotel_smart_bidet_10yr_tco_scenario_matrix.csv
  3. 03_seasonal_inlet_water_temp_thermodynamic_sensitivity.csv

Primary measured hardware anchors (strictly unchanged):
  Li, Z. (2026). Electric Bidet Toilet Seat Factory Engineering Benchmark Dataset
  (Version 1.0). Zenodo. https://doi.org/10.5281/zenodo.25475968
  Test environment: Ambient 23 +/- 2 deg C; inlet water 15 +/- 2 deg C.
    - Anchor A (0 wash+dry cycles/day, pure standby):
        Instant (Tankless) = 0.05 kW*h/day; Storage-Tank = 0.10 kW*h/day
    - Anchor B (10 wash+dry cycles/day, active usage):
        Instant (Tankless) = 0.50 kW*h/day; Storage-Tank = 0.60 kW*h/day

Intermediate occupied-day frequencies (2, 4, 6 cycles/day) and multi-room hotel
occupancy/fleet totals are explicitly modeled as piecewise-linear scenario
interpolations between Anchors A and B:
    E(c) = E_0 + (c / 10) * (E_10 - E_0)
They are NOT additional workshop bench measurements and do NOT constitute a
guaranteed hotel utility-bill savings claim.
"""

from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import Dict, List


# =============================================================================
# 1. Verified Hardware Bench Anchors (Zenodo DOI: 10.5281/zenodo.25475968)
# =============================================================================
INSTANT_E0 = Decimal("0.05")    # kWh/day at 0 cycles/day (pure standby)
INSTANT_E10 = Decimal("0.50")   # kWh/day at 10 wash+dry cycles/day
STORAGE_E0 = Decimal("0.10")    # kWh/day at 0 cycles/day (pure standby)
STORAGE_E10 = Decimal("0.60")   # kWh/day at 10 wash+dry cycles/day

DAYS_PER_YEAR = Decimal("365")
HORIZON_YEARS = Decimal("10")
DISCOUNT_RATE = Decimal("0.05")

# Exact 10-year Present Value Annuity Factor at 5% real discount rate (end-of-year)
PVAF_10YR_5PCT = sum(
    (Decimal("1") / ((Decimal("1") + DISCOUNT_RATE) ** year) for year in range(1, 11)),
    Decimal("0"),
)

# Scenario grid
OCCUPANCY_RATES = [Decimal("0.50"), Decimal("0.65"), Decimal("0.75"), Decimal("0.85")]
OCCUPIED_DAY_CYCLES = [2, 4, 6, 10]
ROOM_FLEET_SIZES = [50, 100, 200, 500]  # Starts at 50 rooms (pilot retrofit / MOQ 50 alignment)


# =============================================================================
# 2. Official ECB Foreign Exchange Reference Rates (Dated 2026-12-31)
#    Source: https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml
# =============================================================================
FX_BENCHMARK_DATE = "2026-12-31"
FX_SOURCE_NAME = "European Central Bank (ECB) Euro Foreign Exchange Reference Rates"
FX_SOURCE_URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"

ECB_EUR_TO_CCY: Dict[str, Decimal] = {
    "EUR": Decimal("1.0000"),
    "USD": Decimal("1.0585"),
    "GBP": Decimal("0.83300"),
    "JPY": Decimal("172.11"),
    "KRW": Decimal("1406.06"),
    "AUD": Decimal("1.6330"),
}


def ccy_to_usd_rate(ccy: str) -> Decimal:
    """Exact cross-rate (USD per 1 unit of local currency) derived from ECB EUR rates."""
    if ccy == "USD":
        return Decimal("1")
    return ECB_EUR_TO_CCY["USD"] / ECB_EUR_TO_CCY[ccy]


# =============================================================================
# 3. Official 6-Market Commercial Electricity Tariffs & Grid Emission Factors
#    (Plus Germany as EU Commercial Sub-Benchmark per Study Scope)
# =============================================================================
@dataclass(frozen=True)
class MarketSpec:
    market_code: str
    market_name: str
    market_scope: str  # "Primary_6Market" or "EU_Sub_Benchmark"
    currency: str
    tariff_local_per_kwh: Decimal
    tariff_publisher: str
    tariff_table_or_series: str
    tariff_period: str
    tariff_tax_basis: str
    tariff_official_url: str
    tariff_notes: str
    grid_ef_kg_co2e_per_kwh: Decimal
    grid_ef_unit_native: str
    grid_ef_value_native: str
    grid_ef_publisher: str
    grid_ef_table_or_series: str
    grid_ef_period: str
    grid_ef_boundary: str
    grid_ef_official_url: str
    grid_ef_notes: str


# Exact arithmetic conversions from primary official publications:
# - US EPA eGRID2023: 770.884 lb CO2e/MWh * 0.45359237 kg/lb / 1000 kWh/MWh
US_EF_KG_PER_KWH = Decimal("770.884") * Decimal("0.45359237") / Decimal("1000")
# - UK DESNZ QEP Table 3.4.2 Q3 2026 Small/Medium (500-1,999 MWh, incl CCL): 29.181871764995133 p/kWh
UK_TARIFF_GBP = Decimal("0.291819")
# - Japan METI/EGC FY2025 High-Voltage base (20.54 JPY/kWh excl tax & FIT) + FY2026 FIT surcharge excl 10% consumption tax (4.18 / 1.10 = 3.80 JPY/kWh)
JP_TARIFF_JPY = Decimal("20.54") + (Decimal("4.18") / Decimal("1.10"))
# - Australia AER DMO 2026-27 Ausgrid Small Business flat-rate reference cap: AUD 4,523 / 10,000 kWh incl 10% GST -> / 1.10 excl recoverable GST
AU_TARIFF_AUD = Decimal("4523") / Decimal("10000") / Decimal("1.10")

MARKETS: List[MarketSpec] = [
    MarketSpec(
        market_code="US",
        market_name="United States",
        market_scope="Primary_6Market",
        currency="USD",
        tariff_local_per_kwh=Decimal("0.1407"),
        tariff_publisher="U.S. Energy Information Administration (EIA)",
        tariff_table_or_series="Electric Power Monthly, Table 5.6.B (Commercial Sector, U.S. Total)",
        tariff_period="2026 YTD (Jan-Oct 2026)",
        tariff_tax_basis="All-in retail commercial average revenue per kWh (includes applicable utility-collected surcharges/taxes)",
        tariff_official_url="https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_b",
        tariff_notes="Direct live read from Table 5.6.B: 14.07 cents/kWh (2025 YTD comparator: 13.37 cents/kWh).",
        grid_ef_kg_co2e_per_kwh=US_EF_KG_PER_KWH,
        grid_ef_unit_native="lb CO2e/MWh",
        grid_ef_value_native="770.884",
        grid_ef_publisher="U.S. Environmental Protection Agency (EPA)",
        grid_ef_table_or_series="eGRID2023 Summary Tables (summary_tables_rev2.xlsx, Table 1, U.S. Total Output Emission Rate)",
        grid_ef_period="2023 grid year (published June 2025)",
        grid_ef_boundary="Scope 2 generation output emission rate (CO2e; excludes T&D grid gross loss of 4.2%)",
        grid_ef_official_url="https://www.epa.gov/egrid/summary-data",
        grid_ef_notes="Exact conversion: 770.884 * 0.45359237 / 1000 = 0.349667 kg CO2e/kWh (CO2=767.209, CH4=0.057, N2O=0.008 lb/MWh).",
    ),
    MarketSpec(
        market_code="EU27",
        market_name="European Union (EU-27)",
        market_scope="Primary_6Market",
        currency="EUR",
        tariff_local_per_kwh=Decimal("0.1800"),
        tariff_publisher="Eurostat (European Commission)",
        tariff_table_or_series="Dataset nrg_pc_205 (Non-household electricity prices, Band IC: 500-1,999 MWh/yr, EU27_2020)",
        tariff_period="2026-S1 (updated 2026-10-19)",
        tariff_tax_basis="Excluding VAT and other recoverable taxes and levies (X_VAT; includes non-recoverable levies)",
        tariff_official_url="https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table?lang=en",
        tariff_notes="Direct live read from Eurostat REST API (2025-S2 comparator: 0.1837 EUR/kWh; excl. all taxes X_TAX: 0.1466 EUR/kWh).",
        grid_ef_kg_co2e_per_kwh=Decimal("0.183400"),
        grid_ef_unit_native="g CO2e/kWh",
        grid_ef_value_native="183.4",
        grid_ef_publisher="European Environment Agency (EEA)",
        grid_ef_table_or_series="Greenhouse gas emission intensity of electricity generation in Europe (EU-27)",
        grid_ef_period="2024 (2023 comparator: 205.7-210 g CO2e/kWh; 2025 preliminary ~3% lower)",
        grid_ef_boundary="Public electricity production GHG emissions divided by gross electricity generation",
        grid_ef_official_url="https://www.eea.europa.eu/en/analysis/indicators/greenhouse-gas-emission-intensity-of-1",
        grid_ef_notes="EEA indicator tracks gross generation CO2e intensity; country intensities vary widely across EU Member States.",
    ),
    MarketSpec(
        market_code="DE",
        market_name="Germany (EU Commercial Sub-Benchmark)",
        market_scope="EU_Sub_Benchmark",
        currency="EUR",
        tariff_local_per_kwh=Decimal("0.2058"),
        tariff_publisher="Eurostat (European Commission)",
        tariff_table_or_series="Dataset nrg_pc_205 (Non-household electricity prices, Band IC: 500-1,999 MWh/yr, DE)",
        tariff_period="2026-S1 (updated 2026-10-19)",
        tariff_tax_basis="Excluding VAT and other recoverable taxes and levies (X_VAT; includes non-recoverable levies)",
        tariff_official_url="https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table?lang=en",
        tariff_notes="Direct live read from Eurostat REST API (2025-S2 comparator: 0.2264 EUR/kWh; excl. all taxes X_TAX: 0.1572 EUR/kWh).",
        grid_ef_kg_co2e_per_kwh=Decimal("0.301060"),
        grid_ef_unit_native="g CO2e/kWh",
        grid_ef_value_native="301.06",
        grid_ef_publisher="European Environment Agency (EEA)",
        grid_ef_table_or_series="Greenhouse gas emission intensity of electricity generation in Europe (Germany)",
        grid_ef_period="2024 (2023 comparator: 329 g CO2e/kWh)",
        grid_ef_boundary="Public electricity production GHG emissions divided by gross electricity generation",
        grid_ef_official_url="https://www.eea.europa.eu/en/analysis/indicators/greenhouse-gas-emission-intensity-of-1",
        grid_ef_notes="Included as major EU commercial hospitality sub-benchmark alongside EU-27 aggregate.",
    ),
    MarketSpec(
        market_code="UK",
        market_name="United Kingdom",
        market_scope="Primary_6Market",
        currency="GBP",
        tariff_local_per_kwh=UK_TARIFF_GBP,
        tariff_publisher="UK Department for Energy Security and Net Zero (DESNZ)",
        tariff_table_or_series="Quarterly Energy Prices, Table 3.4.2 (Non-domestic electricity, Small/Medium: 500-1,999 MWh/yr)",
        tariff_period="Q3 2026 (provisional, table_341.xlsx)",
        tariff_tax_basis="Including Climate Change Levy (CCL), excluding recoverable VAT",
        tariff_official_url="https://www.gov.uk/government/statistical-data-sets/gas-and-electricity-prices-in-the-non-domestic-sector",
        tariff_notes="Direct read from table_341.xlsx sheet 3.4.2: 29.1819 p/kWh (matches Eurostat Band IC 500-1,999 MWh; Medium 2,000-19,999 MWh is 24.9090 p/kWh; All Non-Domestic Avg is 24.1825 p/kWh).",
        grid_ef_kg_co2e_per_kwh=Decimal("0.130960"),
        grid_ef_unit_native="kg CO2e/kWh",
        grid_ef_value_native="0.13096",
        grid_ef_publisher="UK Department for Energy Security and Net Zero (DESNZ)",
        grid_ef_table_or_series="UK Government GHG Conversion Factors for Company Reporting 2026 (v1.2, ID 7_400_4000_5_1)",
        grid_ef_period="2026 edition (published June 2026)",
        grid_ef_boundary="Scope 2 UK electricity generated (excludes Scope 3 T&D losses of 0.01299 kg CO2e/kWh)",
        grid_ef_official_url="https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2026",
        grid_ef_notes="Direct read from ghg-conversion-factors-2026-flat-format-revised.xlsx: CO2=0.12943, CH4=0.00067, N2O=0.00086 kg CO2e/kWh.",
    ),
    MarketSpec(
        market_code="JP",
        market_name="Japan",
        market_scope="Primary_6Market",
        currency="JPY",
        tariff_local_per_kwh=JP_TARIFF_JPY,
        tariff_publisher="Ministry of Economy, Trade and Industry (METI) — EGC & ANRE",
        tariff_table_or_series="EGC Electricity Trading Report (High-Voltage FY2025 avg 20.54 JPY/kWh) + ANRE FY2026 FIT Surcharge (3.80 JPY/kWh ex-tax)",
        tariff_period="FY2025 base unit price + FY2026 FIT surcharge (May 2026-Apr 2027)",
        tariff_tax_basis="Excluding recoverable 10% consumption tax; includes mandatory statutory FIT renewable surcharge (4.18 JPY/kWh incl. tax -> 3.80 JPY/kWh ex-tax)",
        tariff_official_url="https://www.enecho.meti.go.jp/statistics/electric_power/ep002/results.html",
        tariff_notes="Exact construction: 20.54 + (4.18/1.10) = 24.34 JPY/kWh. EGC Trading Report excludes consumption tax and FIT surcharge; adding statutory FIT reflects true commercial marginal billing.",
        grid_ef_kg_co2e_per_kwh=Decimal("0.423000"),
        grid_ef_unit_native="t-CO2/kWh",
        grid_ef_value_native="0.000423",
        grid_ef_publisher="Ministry of the Environment (MOE) & METI (SHK System)",
        grid_ef_table_or_series="Electricity Supplier Emission Factors — FY2024 Actuals (r08_denki_coefficient_rev4.xlsx, Row 1504 National Average Factor)",
        grid_ef_period="FY2024 actuals (for FY2025/R8 reporting, updated 2026-08-03)",
        grid_ef_boundary="National average electricity CO2 emission factor (SHK statutory basis; CO2 only per Japanese disclosure standard)",
        grid_ef_official_url="https://policies.env.go.jp/earth/ghg-santeikohyo/calc.html",
        grid_ef_notes="Direct read from r08_denki_coefficient_rev4.xlsx Row 1504: 0.000423 t-CO2/kWh = 0.423 kg CO2/kWh (default substitute value: 0.000416).",
    ),
    MarketSpec(
        market_code="KR",
        market_name="South Korea",
        market_scope="Primary_6Market",
        currency="KRW",
        tariff_local_per_kwh=Decimal("172.69"),
        tariff_publisher="Korea Electric Power Corporation (KEPCO) / KPX EPSIS",
        tariff_table_or_series="Average Electricity Sales Unit Price by Contract Class — General Service (Commercial / 일반용)",
        tariff_period="Full-Year 2025 (2024 confirmed comparator: 173.0 KRW/kWh)",
        tariff_tax_basis="Excluding recoverable 10% VAT and 3.7% Electric Power Industry Basis Fund (adding 3.7% fund yields 179.08 KRW/kWh ex-VAT)",
        tariff_official_url="https://epsis.kpx.or.kr/",
        tariff_notes="KEPCO General Service covers commercial buildings, retail, and hospitality properties (revenue divided by kWh sold).",
        grid_ef_kg_co2e_per_kwh=Decimal("0.417300"),
        grid_ef_unit_native="tCO2eq/MWh",
        grid_ef_value_native="0.4173",
        grid_ef_publisher="Greenhouse Gas Inventory and Research Center of Korea (GIR) / Ministry of Environment",
        grid_ef_table_or_series="National Electricity Grid Emission Factor (Consumption-End Basis)",
        grid_ef_period="2023 grid year (announced December 2025; annual update cycle)",
        grid_ef_boundary="Scope 2 national grid consumption-end GHG emission factor (CO2e)",
        grid_ef_official_url="https://www.gir.go.kr/",
        grid_ef_notes="Updated annually under Korea's revised 1-year cycle (down 8.1% from 2020-2022 3-year average of 0.4541 tCO2eq/MWh).",
    ),
    MarketSpec(
        market_code="AU",
        market_name="Australia",
        market_scope="Primary_6Market",
        currency="AUD",
        tariff_local_per_kwh=AU_TARIFF_AUD,
        tariff_publisher="Australian Energy Regulator (AER)",
        tariff_table_or_series="Default Market Offer (DMO) 2026-27 Final Determination (Ausgrid NSW Small Business flat-rate benchmark, 10,000 kWh/yr)",
        tariff_period="FY2026-27 (effective 1 July 2026 to 30 June 2027)",
        tariff_tax_basis="Excluding recoverable 10% GST (derived from official GST-inclusive cap AUD 4,523 / 10,000 kWh / 1.10 = 0.411182 AUD/kWh)",
        tariff_official_url="https://www.aer.gov.au/industry/registers/determinations/default-market-offer-prices-2026-27",
        tariff_notes="DMO is a federal small-business standing-offer reference cap (includes supply+usage); other 2026-27 DMO small-business caps span AUD 3,849 (Energex SEQ) to AUD 5,162 (SA Power Networks) incl. GST. Large-hotel negotiated C&I contracts may be lower.",
        grid_ef_kg_co2e_per_kwh=Decimal("0.590000"),
        grid_ef_unit_native="kg CO2-e/kWh",
        grid_ef_value_native="0.59",
        grid_ef_publisher="Australian Government Department of Climate Change, Energy, the Environment and Water (DCCEEW)",
        grid_ef_table_or_series="National Greenhouse Accounts (NGA) Factors 2026, Table 1 (National Average Scope 2)",
        grid_ef_period="2026 edition (2026-27 reporting cycle; 2025 comparator: 0.62 kg CO2-e/kWh)",
        grid_ef_boundary="Location-based Scope 2 electricity generation factor (excludes Scope 3 T&D losses)",
        grid_ef_official_url="https://www.dcceew.gov.au/climate-change/publications/national-greenhouse-accounts-factors",
        grid_ef_notes="State-level 2026 Scope 2 factors: NSW/ACT 0.60, QLD 0.65, VIC 0.74 kg CO2-e/kWh.",
    ),
]


def q_str(val: Decimal, places: int) -> str:
    fmt = Decimal("1") if places == 0 else Decimal("1." + "0" * places)
    return str(val.quantize(fmt, rounding=ROUND_HALF_UP))


def interpolated_occupied_day_kwh(e0: Decimal, e10: Decimal, cycles: int) -> Decimal:
    """Piecewise-linear scenario interpolation anchored to Zenodo 10.5281/zenodo.25475968."""
    return e0 + (Decimal(cycles) / Decimal("10")) * (e10 - e0)


def build_csv_01(out_dir: Path) -> List[dict]:
    path = out_dir / "01_official_6market_commercial_tariffs_and_grid_factors.csv"
    fieldnames = [
        "market_code",
        "market_name",
        "market_scope",
        "currency",
        "tariff_local_per_kwh",
        "fx_benchmark_date",
        "fx_source",
        "ecb_eur_per_ccy_quote",
        "fx_local_to_usd",
        "tariff_usd_per_kwh",
        "tariff_publisher",
        "tariff_table_or_series",
        "tariff_period",
        "tariff_tax_basis",
        "tariff_official_url",
        "tariff_notes",
        "grid_ef_kg_co2e_per_kwh",
        "grid_ef_value_native",
        "grid_ef_unit_native",
        "grid_ef_publisher",
        "grid_ef_table_or_series",
        "grid_ef_period",
        "grid_ef_boundary",
        "grid_ef_official_url",
        "grid_ef_notes",
    ]
    rows = []
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for m in MARKETS:
            fx_to_usd = ccy_to_usd_rate(m.currency)
            tariff_usd = m.tariff_local_per_kwh * fx_to_usd
            row = {
                "market_code": m.market_code,
                "market_name": m.market_name,
                "market_scope": m.market_scope,
                "currency": m.currency,
                "tariff_local_per_kwh": q_str(m.tariff_local_per_kwh, 6),
                "fx_benchmark_date": FX_BENCHMARK_DATE,
                "fx_source": f"{FX_SOURCE_NAME} ({FX_SOURCE_URL})",
                "ecb_eur_per_ccy_quote": str(ECB_EUR_TO_CCY[m.currency]),
                "fx_local_to_usd": q_str(fx_to_usd, 8),
                "tariff_usd_per_kwh": q_str(tariff_usd, 6),
                "tariff_publisher": m.tariff_publisher,
                "tariff_table_or_series": m.tariff_table_or_series,
                "tariff_period": m.tariff_period,
                "tariff_tax_basis": m.tariff_tax_basis,
                "tariff_official_url": m.tariff_official_url,
                "tariff_notes": m.tariff_notes,
                "grid_ef_kg_co2e_per_kwh": q_str(m.grid_ef_kg_co2e_per_kwh, 6),
                "grid_ef_value_native": m.grid_ef_value_native,
                "grid_ef_unit_native": m.grid_ef_unit_native,
                "grid_ef_publisher": m.grid_ef_publisher,
                "grid_ef_table_or_series": m.grid_ef_table_or_series,
                "grid_ef_period": m.grid_ef_period,
                "grid_ef_boundary": m.grid_ef_boundary,
                "grid_ef_official_url": m.grid_ef_official_url,
                "grid_ef_notes": m.grid_ef_notes,
            }
            w.writerow(row)
            rows.append(row)
    return rows


def build_csv_02(out_dir: Path) -> List[dict]:
    path = out_dir / "02_hotel_smart_bidet_10yr_tco_scenario_matrix.csv"
    fieldnames = [
        "scenario_id",
        "market_code",
        "market_name",
        "market_scope",
        "currency",
        "occupancy_rate",
        "occupied_day_wash_dry_cycles",
        "room_fleet_size",
        "modeling_basis",
        "instant_occupied_day_kwh",
        "storage_occupied_day_kwh",
        "instant_1yr_kwh",
        "storage_1yr_kwh",
        "delta_1yr_kwh_saved",
        "delta_pct_reduction",
        "instant_10yr_kwh",
        "storage_10yr_kwh",
        "delta_10yr_kwh_saved",
        "delta_1yr_cost_local",
        "delta_10yr_undisc_cost_local",
        "delta_10yr_pv5pct_cost_local",
        "delta_1yr_cost_usd",
        "delta_10yr_undisc_cost_usd",
        "delta_10yr_pv5pct_cost_usd",
        "instant_10yr_co2e_kg",
        "storage_10yr_co2e_kg",
        "delta_10yr_co2e_kg_avoided",
        "delta_10yr_co2e_tonnes_avoided",
    ]
    rows = []
    idx = 0
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for m in MARKETS:
            fx_to_usd = ccy_to_usd_rate(m.currency)
            for occ in OCCUPANCY_RATES:
                for cyc in OCCUPIED_DAY_CYCLES:
                    inst_occ = interpolated_occupied_day_kwh(INSTANT_E0, INSTANT_E10, cyc)
                    stor_occ = interpolated_occupied_day_kwh(STORAGE_E0, STORAGE_E10, cyc)
                    basis = (
                        "Direct measured anchors A (0) and B (10) from 10.5281/zenodo.25475968"
                        if cyc == 10
                        else "Piecewise-linear scenario interpolation between anchors A (0) and B (10) of 10.5281/zenodo.25475968"
                    )
                    inst_room_1yr = DAYS_PER_YEAR * (occ * inst_occ + (Decimal("1") - occ) * INSTANT_E0)
                    stor_room_1yr = DAYS_PER_YEAR * (occ * stor_occ + (Decimal("1") - occ) * STORAGE_E0)
                    for rooms in ROOM_FLEET_SIZES:
                        idx += 1
                        r_dec = Decimal(rooms)
                        inst_1yr = inst_room_1yr * r_dec
                        stor_1yr = stor_room_1yr * r_dec
                        delta_1yr_kwh = stor_1yr - inst_1yr
                        delta_pct = (delta_1yr_kwh / stor_1yr) * Decimal("100")

                        inst_10yr = inst_1yr * HORIZON_YEARS
                        stor_10yr = stor_1yr * HORIZON_YEARS
                        delta_10yr_kwh = stor_10yr - inst_10yr

                        # Exact arithmetic identity assertion (0 rounding drift before serialization)
                        assert abs(delta_10yr_kwh - (delta_1yr_kwh * HORIZON_YEARS)) < Decimal("1e-12")

                        delta_1yr_local = delta_1yr_kwh * m.tariff_local_per_kwh
                        delta_10yr_local = delta_10yr_kwh * m.tariff_local_per_kwh
                        delta_10yr_pv_local = delta_1yr_local * PVAF_10YR_5PCT

                        delta_1yr_usd = delta_1yr_local * fx_to_usd
                        delta_10yr_usd = delta_10yr_local * fx_to_usd
                        delta_10yr_pv_usd = delta_10yr_pv_local * fx_to_usd

                        inst_10yr_co2 = inst_10yr * m.grid_ef_kg_co2e_per_kwh
                        stor_10yr_co2 = stor_10yr * m.grid_ef_kg_co2e_per_kwh
                        delta_10yr_co2 = stor_10yr_co2 - inst_10yr_co2
                        assert abs(delta_10yr_co2 - (delta_10yr_kwh * m.grid_ef_kg_co2e_per_kwh)) < Decimal("1e-9")

                        row = {
                            "scenario_id": f"S{idx:03d}_{m.market_code}_O{int(occ*100)}_C{cyc}_R{rooms}",
                            "market_code": m.market_code,
                            "market_name": m.market_name,
                            "market_scope": m.market_scope,
                            "currency": m.currency,
                            "occupancy_rate": q_str(occ, 2),
                            "occupied_day_wash_dry_cycles": str(cyc),
                            "room_fleet_size": str(rooms),
                            "modeling_basis": basis,
                            "instant_occupied_day_kwh": q_str(inst_occ, 4),
                            "storage_occupied_day_kwh": q_str(stor_occ, 4),
                            "instant_1yr_kwh": q_str(inst_1yr, 2),
                            "storage_1yr_kwh": q_str(stor_1yr, 2),
                            "delta_1yr_kwh_saved": q_str(delta_1yr_kwh, 2),
                            "delta_pct_reduction": q_str(delta_pct, 2),
                            "instant_10yr_kwh": q_str(inst_10yr, 2),
                            "storage_10yr_kwh": q_str(stor_10yr, 2),
                            "delta_10yr_kwh_saved": q_str(delta_10yr_kwh, 2),
                            "delta_1yr_cost_local": q_str(delta_1yr_local, 2),
                            "delta_10yr_undisc_cost_local": q_str(delta_10yr_local, 2),
                            "delta_10yr_pv5pct_cost_local": q_str(delta_10yr_pv_local, 2),
                            "delta_1yr_cost_usd": q_str(delta_1yr_usd, 2),
                            "delta_10yr_undisc_cost_usd": q_str(delta_10yr_usd, 2),
                            "delta_10yr_pv5pct_cost_usd": q_str(delta_10yr_pv_usd, 2),
                            "instant_10yr_co2e_kg": q_str(inst_10yr_co2, 2),
                            "storage_10yr_co2e_kg": q_str(stor_10yr_co2, 2),
                            "delta_10yr_co2e_kg_avoided": q_str(delta_10yr_co2, 2),
                            "delta_10yr_co2e_tonnes_avoided": q_str(delta_10yr_co2 / Decimal("1000"), 4),
                        }
                        w.writerow(row)
                        rows.append(row)
    return rows


def build_csv_03(out_dir: Path) -> List[dict]:
    """
    Theoretical sensible-heat thermodynamic boundary Q = m * c_p * dT.
    Strictly labeled as first-principles water physics (NOT workshop bench testing).
    """
    path = out_dir / "03_seasonal_inlet_water_temp_thermodynamic_sensitivity.csv"
    cp_kj_per_kg_k = Decimal("4.184")
    kj_per_kwh = Decimal("3600")
    t_target_c = Decimal("37.0")
    t_ref_c = Decimal("15.0")  # Zenodo 10.5281/zenodo.25475968 reference inlet water temperature
    eta_practical = Decimal("0.95")

    climate_temps = [
        (Decimal("5.0"), "Cold-winter northern climate (e.g., Northern US, Northern Europe, Hokkaido)"),
        (Decimal("10.0"), "Cool temperate winter / spring-autumn transition"),
        (Decimal("15.0"), "Reference factory bench inlet baseline (Zenodo 10.5281/zenodo.25475968)"),
        (Decimal("20.0"), "Warm temperate / summer municipal supply"),
        (Decimal("25.0"), "Subtropical / warm coastal supply"),
        (Decimal("28.0"), "Tropical municipal supply (e.g., Southern coastal / low-latitude hotels)"),
    ]
    # Parametric illustrative wash-water mass per cycle (kg ~ L at rho ~ 1.0 kg/L);
    # NOT a claimed fixed factory wash duration (v1.0 did not log wash duration in seconds).
    wash_masses_kg = [Decimal("0.30"), Decimal("0.50"), Decimal("0.70")]

    fieldnames = [
        "climate_band",
        "inlet_water_temp_c",
        "target_wash_temp_c",
        "delta_t_k",
        "parametric_wash_mass_kg_per_cycle",
        "ideal_sensible_heat_kj_per_cycle",
        "ideal_electrical_kwh_per_cycle_eta100",
        "practical_electrical_kwh_per_cycle_eta95",
        "delta_kwh_per_cycle_vs_15c_ref_eta100",
        "pct_thermal_load_shift_vs_15c_ref",
        "illustrative_10cycles_day_shift_kwh_eta100",
        "data_classification",
    ]
    rows = []
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for t_in, band in climate_temps:
            dt = t_target_c - t_in
            dt_ref = t_target_c - t_ref_c
            pct_shift = ((dt - dt_ref) / dt_ref) * Decimal("100")
            for m_kg in wash_masses_kg:
                q_kj = m_kg * cp_kj_per_kg_k * dt
                q_kwh_100 = q_kj / kj_per_kwh
                q_kwh_95 = q_kwh_100 / eta_practical
                q_ref_kwh_100 = (m_kg * cp_kj_per_kg_k * dt_ref) / kj_per_kwh
                dq_kwh = q_kwh_100 - q_ref_kwh_100
                dq_10c_day = dq_kwh * Decimal("10")

                row = {
                    "climate_band": band,
                    "inlet_water_temp_c": q_str(t_in, 1),
                    "target_wash_temp_c": q_str(t_target_c, 1),
                    "delta_t_k": q_str(dt, 1),
                    "parametric_wash_mass_kg_per_cycle": q_str(m_kg, 2),
                    "ideal_sensible_heat_kj_per_cycle": q_str(q_kj, 3),
                    "ideal_electrical_kwh_per_cycle_eta100": q_str(q_kwh_100, 6),
                    "practical_electrical_kwh_per_cycle_eta95": q_str(q_kwh_95, 6),
                    "delta_kwh_per_cycle_vs_15c_ref_eta100": q_str(dq_kwh, 6),
                    "pct_thermal_load_shift_vs_15c_ref": q_str(pct_shift, 2),
                    "illustrative_10cycles_day_shift_kwh_eta100": q_str(dq_10c_day, 5),
                    "data_classification": "Theoretical thermodynamic boundary Q=m*cp*dT (cp=4.184 kJ/kg*K, rho~1.0 kg/L); NOT factory bench measurement",
                }
                w.writerow(row)
                rows.append(row)
    return rows


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    rows_01 = build_csv_01(out_dir)
    rows_02 = build_csv_02(out_dir)
    rows_03 = build_csv_03(out_dir)

    print(f"Generated CSV 01: {len(rows_01)} market benchmark rows")
    print(f"Generated CSV 02: {len(rows_02)} hotel TCO scenario rows")
    print(f"Generated CSV 03: {len(rows_03)} thermodynamic sensitivity rows")
    print(f"Exact 10-year 5% PVAF: {q_str(PVAF_10YR_5PCT, 8)}")

    # Print headline 100-room, 75% occupancy, 6 cycles/day (mid-high commercial) AND 10 cycles/day (Anchor B) summary
    for cyc_target, label in [(6, "100 rooms | 75% occ | 6 cycles/day (interpolated mid-high)"), (10, "100 rooms | 75% occ | 10 cycles/day (direct Anchor B)")]:
        print(f"\n=== HEADLINE SUMMARY: {label} ===")
        for r in rows_02:
            if r["room_fleet_size"] == "100" and r["occupancy_rate"] == "0.75" and r["occupied_day_wash_dry_cycles"] == str(cyc_target):
                print(
                    f"  {r['market_code']:4s} | 10yr kWh saved={r['delta_10yr_kwh_saved']:>9s} ({r['delta_pct_reduction']}%) "
                    f"| Local 10yr={r['delta_10yr_undisc_cost_local']:>12s} {r['currency']} "
                    f"| USD 10yr={r['delta_10yr_undisc_cost_usd']:>9s} (PV5%={r['delta_10yr_pv5pct_cost_usd']:>8s}) "
                    f"| CO2e avoided={r['delta_10yr_co2e_kg_avoided']:>9s} kg ({r['delta_10yr_co2e_tonnes_avoided']} t)"
                )


if __name__ == "__main__":
    main()
