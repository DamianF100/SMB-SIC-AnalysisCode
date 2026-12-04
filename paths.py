"""Where the notebooks look for their input data and save the figures.

All paths are relative to this repository, so the code runs unchanged on any
computer once the data are in data/ (see README.md). To keep the data
somewhere else, change DATA_DIR.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"

# Zenodo record of this paper: monthly time series, change maps and model masks
ZENODO = DATA_DIR / "zenodo"
MASKS = ZENODO / "masks"          # one folder per model grid, e.g. masks/RACMO_MPI/
CHANGEMAPS = ZENODO / "changemaps"  # 1995-2014 means and 2080-2099 changes on the RCM grids

# Third-party data (see README.md for where to download them)
MODELS = DATA_DIR / "models"      # RCM output, one folder per run, e.g. models/RACMO_MPI/
CMIP6 = DATA_DIR / "cmip6"        # GCM output, one folder per model, e.g. cmip6/CESM2/
OBS = DATA_DIR / "obs"            # GRACE, ice discharge, satellite sea ice, Bedmap2, indices

# Written by the code
PROCESSED = DATA_DIR / "processed"  # output of the Processing notebooks
CACHE = DATA_DIR / "cache"          # climatologies computed from the model output
FIGURES = ROOT / "figures"          # figures (PDF + PNG) and the tables saved with them
