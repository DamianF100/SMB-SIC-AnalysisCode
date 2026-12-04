# Code: Common drivers for Antarctic sea ice decline and SMB increases

Jupyter notebooks for the figures of *Common drivers for Antarctic sea ice decline and SMB increases reveal two possible futures* (submitted to *Weather and Climate Dynamics*).

The processed time series, change maps and model masks are published on Zenodo: 10.5281/zenodo.24834805. Figures that show maps also need the large model and satellite files, which are available from their original archives (see [Data](#data)).

## Quick start

```bash
git clone https://github.com/DamianF100/<repo>.git
cd <repo>
pip install -r requirements.txt
```

1. Download the Zenodo record and unpack all zip files into `data/zenodo/` (each zip contains one folder, e.g. `data/zenodo/SMB/`).
2. Open any figure notebook and run all cells. Figures are saved to `figures/` as PDF and PNG.

The notebooks that only use `data/zenodo/` (see the table below) run without any further downloads.

## Figures

| Figure | Notebook | Needs more than `data/zenodo/` |
|---|---|---|
| 1 | `f01_mask_sectors.ipynb` | – |
| 2 | `f02_timeseries_smb.ipynb` | GRACE, discharge |
| 3 | `f03_timeseries_sia.ipynb` | RACMO `siconca`, OSI SAF |
| 4 | `f04_correlation_pr_sia_sectors.ipynb` | – |
| 5, 6, C5 | `f05_f06_C05_leadlag.ipynb` | – |
| 7 | `f07_spatial_ENSO_SAM.ipynb` | RACMO `siconca` and `pr` (SSP3-7.0) |
| 8, C6, C7 | `f08_C06_C07_C08_king_regression.ipynb` | – |
| C8 | `f08_C06_C07_C08_king_regression.ipynb` | GRACE, discharge; observed SAM and Niño 3.4 are downloaded |
| A1 | `A01_timeseries_pr_eva.ipynb` | – |
| A2 | `A02_mask_zones.ipynb` | Bedmap2 |
| B1 | `B01_monthly_seaice.ipynb` | – |
| B2 | `B02_correlation_pr_sia_zones.ipynb` | – |
| B3 | `B03_TAS.ipynb` | RCM `tas` and `siconca` |
| C1, C2 | `C01_timeseries_ENSO.ipynb`, `C02_timeseries_SAM.ipynb` | observed indices are downloaded |
| C3, C4 | `C03_C04_wavelet_analysis.ipynb` | – |

Each notebook starts with a short description of the figure and its inputs. Notebooks with several figures (`f05…`, `f08…`) must be run from top to bottom.

## Processing

The notebooks in `Processing/` compute the time series published on Zenodo from the model and satellite output. They are only needed to reproduce the Zenodo files themselves.

| Notebook | Output in `data/processed/` |
|---|---|
| `SMB_monthly_timeseries.ipynb` | `SMB/`: precipitation, evaporation/sublimation and SMB of the ice sheet |
| `SMB_comparison_zones.ipynb` | `SMB/Zones/`: the same by elevation zone |
| `SMB_comparison_sectors.ipynb` | `SMB/Sectors/`: precipitation by longitude sector |
| `SeaIce_ESA_OSI_SAF.ipynb` | `SeaIce/`: satellite sea ice area |
| `ENSO_index.ipynb` | `ENSO_SAM/`: relative Niño 3.4 index of CESM2 and MPI-ESM1-2-LR |
| `SAM_index.ipynb` | `ENSO_SAM/`: SAM index of CESM2 and MPI-ESM1-2-LR |

`make_zenodo_files.py` then writes the Zenodo CSV files (run names, units, rounding) from `data/processed/` to `data/zenodo/`:

```bash
python Processing/make_zenodo_files.py
```

## Data

All paths are set in `paths.py`. Put the data in this layout (or edit `paths.py`):

```
data/
├── zenodo/                    Zenodo record (unpacked as is)
│   ├── SMB/  SeaIce/  ClimateIndices/
│   ├── changemaps/            1995–2014 means and 2080–2099 changes on the RCM grids
│   └── masks/<run>/           land, sea, zone and sector masks of each model grid
├── models/<run>/              RCM output, NetCDF, e.g. data/models/RACMO_CESM2/siconca_*.nc
├── cmip6/<model>/             CMIP6 output of the driving GCMs (Processing only)
├── obs/
│   ├── grace/AIS_GMB_basin.dat
│   ├── discharge/csv/<bed>/AIS_discharge_<bed>_IMAU.csv
│   ├── discharge/balance/balance_discharge.nc
│   ├── seaice/osisaf/         OSI SAF monthly sea ice concentration
│   ├── seaice/esacci/         ESA CCI monthly sea ice concentration (Processing only)
│   ├── bedmap2/bedmap2_surface.tif
│   └── indices/               observed SAM and Niño 3.4 (downloaded automatically)
├── processed/                 written by Processing/
└── cache/                     intermediate files written by the notebooks
figures/                       output figures
```

`<run>` is one of `HCLIM_MPI`, `HCLIM_CESM2`, `RACMO_MPI`, `RACMO_CESM2`, `RACMO_ERA5`, `HCLIM_ERA5`. Each notebook finds its files by variable name (e.g. `siconca_*.nc`), so the original file names can be kept.

### Where to get the external data

| Data | Folder | Source |
|---|---|---|
| HCLIM and RACMO2.4p1 output (`pr`, `evspsbl`, `siconca`, `tas`) | `data/models/<run>/` | https://cordex.dmi.dk/thredds/fileServer/esg_cordex/PolarRes/ANT-12 |
| CMIP6 CESM2 and MPI-ESM1-2-LR, historical and SSP3-7.0 (`pr`, `evspsbl`, `tos`, `psl`) | `data/cmip6/<model>/` | ESGF, https://esgf.llnl.gov (CESM2 member r11i1p1f1; MPI-ESM1-2-LR member r1i1p1f1) |
| GRACE mass change, ESA Antarctic Ice Sheet CCI, gravimetric mass balance, basin product v5.2 | `data/obs/grace/` | https://doi.org/10.5281/zenodo.20628977 |
| Ice discharge for four bed topographies, and balance discharge | `data/obs/discharge/` | https://doi.org/10.5281/zenodo.15826972 |
| OSI SAF sea ice concentration climate data record, OSI-450-a1 and interim OSI-430-a | `data/obs/seaice/osisaf/` | EUMETSAT OSI SAF, https://osi-saf.eumetsat.int or https://cds.climate.copernicus.eu/datasets/satellite-sea-ice-concentration|
| ESA CCI sea ice concentration Version 3 | `data/obs/seaice/esacci/` | ESA Climate Change Initiative, https://climate.esa.int or https://cds.climate.copernicus.eu/datasets/satellite-sea-ice-concentration|
| Bedmap2 surface elevation (Fretwell et al., 2013) | `data/obs/bedmap2/` | British Antarctic Survey, https://www.bas.ac.uk/project/bedmap-2/ |
| Observed SAM (Marshall, 2003) and Niño 3.4 (ERSSTv5) | `data/obs/indices/` | downloaded by the notebooks from BAS and NOAA PSL |

## Requirements

Python 3.10 or newer and the packages in `requirements.txt`. `wcd_style.py` sets the common figure style (Copernicus figure widths, Arial, PDF and PNG export); if Arial is not installed, a similar font is used.

## Licence

Code: MIT. Data: see the Zenodo record.
