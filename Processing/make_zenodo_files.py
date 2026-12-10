"""
Make the CSV files of the Zenodo record from the processed time series.

Reads data/processed/ (written by the other Processing notebooks) and writes
data/zenodo/{SMB,SeaIce,ClimateIndices}/. The changes are only formatting:
run names, `YYYY-MM` time stamps, sea ice in 10^6 km2, one file per variable,
rounding (Gt: 3 decimals, sea ice: 6, indices: 4).

    python make_zenodo_files.py
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from paths import PROCESSED, ZENODO  # noqa: E402


def read(path):
    return pd.read_csv(PROCESSED / path, index_col=0, parse_dates=True)


def save(df, sub, name, decimals):
    (ZENODO / sub).mkdir(parents=True, exist_ok=True)
    df = df.copy()
    df.index = pd.DatetimeIndex(df.index).strftime("%Y-%m")
    df.index.name = "time"
    df = df.dropna(how="all")
    df.round(decimals).to_csv(ZENODO / sub / name, na_rep="", float_format=f"%.{decimals}f")
    print(f"{sub}/{name}: {df.shape[1]} columns, {df.index[0]} to {df.index[-1]}")


RUNS = {"CESM2_GCM": "CESM2", "MPI_GCM": "MPI-ESM1-2-LR",
        "HCLIM_CESM": "HCLIM_CESM2", "HCLIM_MPI": "HCLIM_MPI-ESM1-2-LR",
        "RACMO_CESM": "RACMO_CESM2", "RACMO_MPI": "RACMO_MPI-ESM1-2-LR",
        "ERA5": "RACMO_ERA5", "HCLIM_ERA5": "HCLIM_ERA5"}
ZONES = {"SHELFS": "iceshelves", "BELOW2000": "grounded_below2000m",
         "ABOVE2000": "grounded_above2000m"}
SECTORS = ["Weddell", "Indian", "WestPacific", "Ross", "AmundsenBellingshausen"]
SECTOR_RUNS = {"HCLIM_CESM2": "HCLIM_CESM2", "HCLIM_MPI": "HCLIM_MPI-ESM1-2-LR",
               "RACMO_CESM2": "RACMO_CESM2", "RACMO_MPI": "RACMO_MPI-ESM1-2-LR"}

# ---------------------------------------------------- SMB of the whole ice sheet
for var, name in [("pr", "precipitation"), ("evspsbl", "evaporation_sublimation"),
                  ("smb", "SMB")]:
    df = read(f"SMB/{var}_monthly_results.csv").rename(columns=RUNS)[list(RUNS.values())]
    save(df, "SMB", f"AIS_{name}_monthly.csv", 3)

# ------------------------------------------------------------- elevation zones
zone_runs = {"HCLIM_MPI": "HCLIM_MPI-ESM1-2-LR", "HCLIM_CESM": "HCLIM_CESM2",
             "RACMO_MPI": "RACMO_MPI-ESM1-2-LR", "RACMO_CESM": "RACMO_CESM2",
             "ERA5": "RACMO_ERA5"}
for var, name in [("pr", "precipitation"), ("evspsbl", "evaporation_sublimation"),
                  ("smb", "SMB")]:
    df = read(f"SMB/Zones/{var}_zones.csv")
    out = pd.DataFrame({f"{new}_{ZONES[z]}": df[f"{old}_{z}"]
                        for old, new in zone_runs.items() for z in ZONES})
    if var != "pr":   # RACMO-ERA5 evaporation of the zones is not in Gt (see README)
        out = out.drop(columns=[c for c in out if c.startswith("RACMO_ERA5")])
    save(out, "SMB", f"AIS_{name}_by_elevation_zone_monthly.csv", 3)

# ------------------------------------------------------ precipitation by sector
# One file per run, with one column per sector (Gt per month).
df = pd.concat([read(f"SMB/Sectors/pr_monthly_results_sector_{old}.csv")[SECTORS]
                .add_prefix(new + "_") for old, new in SECTOR_RUNS.items()], axis=1)
save(df, "SMB", "AIS_precipitation_by_sector_monthly.csv", 3)

# ------------------------------------------------------------------- sea ice
# The model files hold the domain-mean concentration (HCLIM in %, RACMO as a
# fraction) and, by sector, concentration x cell area in m2 (HCLIM in % m2).
HCLIM_AREA, RACMO_AREA = 37005589.31, 36907297.26          # domain areas (km2)
m = read("SeaIce/SeaIce_monthly_results_mean.csv")
sia = pd.DataFrame({"HCLIM_CESM2": m["HCLIM_CESM"] * 1e-8 * HCLIM_AREA,
                    "HCLIM_MPI-ESM1-2-LR": m["HCLIM_MPI"] * 1e-8 * HCLIM_AREA,
                    "RACMO_CESM2": m["RACMO_CESM"] * 1e-6 * RACMO_AREA,
                    "RACMO_MPI-ESM1-2-LR": m["RACMO_MPI"] * 1e-6 * RACMO_AREA})
sia.loc[sia.index > "2100-12-01", "HCLIM_CESM2"] = np.nan          # after the end of the run
sia.loc[sia.index > "2099-12-01", "HCLIM_MPI-ESM1-2-LR"] = np.nan
save(sia, "SeaIce", "sea_ice_area_RCM_domain_monthly.csv", 6)

to_mkm2 = {"HCLIM_CESM2": 1e14, "HCLIM_MPI": 1e14, "RACMO_CESM2": 1e12, "RACMO_MPI": 1e12}
parts = []
for old, new in SECTOR_RUNS.items():
    s = read(f"SeaIce/Sectors/SeaIce_monthly_results_{old}.csv")[SECTORS] / to_mkm2[old]
    s = s[s.index <= ("2100-12-01" if "CESM2" in old else "2099-12-01")]
    parts.append(s.add_prefix(new + "_"))
save(pd.concat(parts, axis=1), "SeaIce", "sea_ice_area_by_sector_monthly.csv", 6)

obs = pd.concat([read("SeaIce/SeaIce_monthly_OSI.csv")["sia"].rename("OSI_SAF"),
                 read("SeaIce/SeaIce_ESA_CCI.csv")["sia"].rename("ESA_CCI")], axis=1)
save(obs, "SeaIce", "sea_ice_area_observations_monthly.csv", 6)

# ------------------------------------------------------------- climate indices
for tag, model in [("CESM2", "CESM2"), ("MPI", "MPI-ESM1-2-LR")]:
    d = read(f"ENSO_SAM/rel_nino34_indices_{tag}.csv").drop(columns="month")
    d = d[(d.index >= "1950-01-01") & (d.index <= "2100-12-01")]
    d = d.rename(columns={"sliding_sigma_30yr": "nino34_relative_sigma_30yr"})
    save(d, "ClimateIndices", f"nino34_{model}_monthly.csv", 4)
for model in ["CESM2", "MPI-ESM1-2-LR"]:
    d = pd.read_csv(PROCESSED / "ENSO_SAM" / f"sam_{model}_monthly.csv")
    d.index = pd.to_datetime(dict(year=d.year, month=d.month, day=1))
    save(d[["experiment", "sam", "season", "season_year"]], "ClimateIndices",
         f"sam_{model}_monthly.csv", 4)
