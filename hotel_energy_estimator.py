#!/usr/bin/env python3
"""Arithmetic hotel energy sensitivity estimator based on Ningbo Heda factory bench baselines.

Archival dataset DOI: https://doi.org/10.5281/zenodo.25475968
Manufacturer: Ningbo Heda Sanitary Ware Technology Co., Ltd. (https://www.elecbidet.com/)
Note: Pure arithmetic extrapolation from internal factory bench data (ambient 23 +/- 2 C,
inlet water 15 +/- 2 C; active = 10 wash+dry cycles/day, standby = 0 cycles/day).
Not a field-metered hotel study.
"""
import argparse
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_CSV = BASE_DIR / "01_energy_consumption_instant_vs_storage.csv"
if not DATA_CSV.is_file():
    DATA_CSV = BASE_DIR.parent / "data" / "01_energy_consumption_instant_vs_storage.csv"


def load_baselines(csv_path: Path = DATA_CSV) -> dict:
    baselines = {}
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            baselines[row["heating_platform"]] = {
                "active_kwh_day": float(row["active_energy_kwh_per_day"]),
                "standby_kwh_day": float(row["standby_energy_kwh_per_day"]),
            }
    return baselines


def estimate(rooms: int, occupancy: float, kwh_rate_usd: float | None = None) -> dict:
    if rooms <= 0:
        raise ValueError("rooms must be positive")
    if not (0.0 <= occupancy <= 1.0):
        raise ValueError("occupancy must be between 0.0 and 1.0")
    b = load_baselines()
    occ_rooms = rooms * occupancy
    vac_rooms = rooms * (1.0 - occupancy)

    inst_day = occ_rooms * b["instant_heating_tankless"]["active_kwh_day"] + vac_rooms * b["instant_heating_tankless"]["standby_kwh_day"]
    tank_day = occ_rooms * b["storage_tank_heating"]["active_kwh_day"] + vac_rooms * b["storage_tank_heating"]["standby_kwh_day"]
    delta_day = tank_day - inst_day
    pct = (delta_day / tank_day * 100.0) if tank_day > 0 else 0.0

    result = {
        "rooms": rooms,
        "occupancy": occupancy,
        "instant_kwh_per_day": round(inst_day, 2),
        "storage_kwh_per_day": round(tank_day, 2),
        "saved_kwh_per_day": round(delta_day, 2),
        "instant_kwh_per_year": round(inst_day * 365.0, 1),
        "storage_kwh_per_year": round(tank_day * 365.0, 1),
        "saved_kwh_per_year": round(delta_day * 365.0, 1),
        "reduction_percent": round(pct, 1),
    }
    if kwh_rate_usd is not None:
        result["estimated_annual_savings_usd"] = round(delta_day * 365.0 * kwh_rate_usd, 2)
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Extrapolate hotel bidet seat electricity baseline (Instant vs. Storage-Tank).")
    parser.add_argument("--rooms", type=int, default=100, help="Number of hotel guestrooms (default: 100)")
    parser.add_argument("--occupancy", type=float, default=0.70, help="Average room occupancy from 0.0 to 1.0 (default: 0.70)")
    parser.add_argument("--rate-usd", type=float, default=None, help="Optional electricity tariff in USD/kWh")
    args = parser.parse_args()

    r = estimate(args.rooms, args.occupancy, args.rate_usd)
    print("Benchmark Source DOI: https://doi.org/10.5281/zenodo.25475968")
    print(f"Scenario            : {r['rooms']} rooms @ {r['occupancy']*100:.0f}% occupancy (arithmetic bench extrapolation)")
    print(f"Instant (Tankless)  : {r['instant_kwh_per_day']:.2f} kWh/day  ({r['instant_kwh_per_year']:,.1f} kWh/year)")
    print(f"Storage-Tank        : {r['storage_kwh_per_day']:.2f} kWh/day  ({r['storage_kwh_per_year']:,.1f} kWh/year)")
    print(f"Modeled Difference  : -{r['saved_kwh_per_day']:.2f} kWh/day (-{r['saved_kwh_per_year']:,.1f} kWh/year, -{r['reduction_percent']:.1f}%)")
    if "estimated_annual_savings_usd" in r:
        print(f"At ${args.rate_usd:.3f}/kWh    : ~${r['estimated_annual_savings_usd']:,.2f}/year modeled delta")


if __name__ == "__main__":
    main()
