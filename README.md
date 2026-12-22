# Arctic Precipitation from ERA5 (1979–2024)

## What

An end-to-end, reproducible analysis of precipitation over the Arctic
(66.5°N–90°N) using ERA5 monthly-mean reanalysis data: seasonal cycle,
long-term trend, and extreme precipitation years.

## Why

The Arctic is warming faster than anywhere else on Earth, and its
precipitation regime — how much falls, in which season, and in what
form — is changing with it. Quantifying that change from a consistent
multi-decadal record is a basic building block for Arctic climate
research.

## Data & Methods

- **Data:** ERA5 single-levels monthly means, `total_precipitation`,
  1979–2024, retrieved from the Copernicus Climate Data Store (CDS) API.
- **Tools:** Python, xarray, pandas, matplotlib, Cartopy.
- **Processing:** unit conversion from mean daily rate (m/day) to
  monthly totals (mm/month); cosine-of-latitude area weighting for
  Arctic-mean time series. See `notebooks/02_cleaning.ipynb` for details
  and sanity checks.

## Key findings

<!-- TODO: fill in after running the analysis. Three numbers, e.g.:
1. Arctic annual precipitation changed by X mm/decade over 1979-2024.
2. The increase is largest in <season>.
3. <Year> was the wettest year in the record at X mm.
Do not publish numbers that did not come out of the notebooks. -->

Work in progress.

## How to reproduce

```bash
conda env create -f environment.yml
conda activate arctic-precip
```

You need a free CDS account and a `~/.cdsapirc` file with your API key
(see `notebooks/01_download.ipynb`). Then run the notebooks in order:

1. `notebooks/01_download.ipynb` — download ERA5 data
2. `notebooks/02_cleaning.ipynb` — clean, convert units, quality checks
3. `notebooks/03_analysis.ipynb` — seasonal cycle, trend, extremes
4. `notebooks/04_visualization.ipynb` — maps and figures

## Repository structure

```
├── notebooks/    # numbered, run in order
├── src/          # shared helper functions
├── data/         # raw (not in git) and processed data
└── figures/      # output figures
```
