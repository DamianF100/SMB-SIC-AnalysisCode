# Figure code: Antarctic sea ice decline and SMB increase

Python scripts for the figures of *Common drivers for Antarctic sea ice decline and SMB increases reveal two possible futures* (submitted to *Weather and Climate Dynamics*).

## Figures

| Figure | Script |
|---|---|
| 1–8 | `f01_sectors.py` … `f08_king_regression.py` |
| A1–A2 | `A01_precip_evap.py`, `A02_elevation_zones.py` |
| B1–B3 | `B01_seaice_pr_monthly.py`, `B02_corr_seaice_pr_zones.py`, `B03_tas_seaice.py` |
| C1–C8 | `C01_nino34.py` … `C08_king_obs.py` (C3 and C4 from `C03_C04_enso_intensity.py`) |

Some scripts reuse data from an earlier script in the same Python session:

| Run this … | … after |
|---|---|
| `f06`, `C05` | `f05_leadlag.py` |
| `C06` | `f08_king_regression.py` |
| `C07` | `C06_king_windows.py` |
| `A02` | Bedmap2 loaded as `topo_surface` |

## Usage

`wcd_style.py` sets the common figure style: Copernicus widths, fonts, and PDF/PNG export. Set `STYLE_DIR` (at the top of each script) and `OUT_DIR` (in `wcd_style.py`), and the input paths at the top of each script. The input data are not included.

## Requirements

`numpy pandas scipy xarray netCDF4 dask matplotlib cartopy pymannkendall pycwt`, optionally `cmcrameri` and `rioxarray`.