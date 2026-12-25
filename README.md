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

1. **The Arctic is getting wetter.** Arctic-mean annual precipitation
   averaged 404 mm/year over 1979–2024 and increased by
   **+9.9 mm/decade (95% CI +6.9 to +12.9; +2.4 %/decade, 95% CI
   +1.7 to +3.2 %/decade)**, a highly significant trend
   (linear regression, r = 0.71, p = 3×10⁻⁸).
2. **Strong seasonal cycle, faster relative growth in winter.**
   Precipitation peaks in August (48 mm/month) and bottoms out in
   April (24 mm/month); summer (JJA, 126 mm/season) delivers about
   1.6× the spring (MAM, 77 mm/season) total. The relative trend is
   larger in winter (DJF: +2.2 %/decade, 95% CI −0.1 to +4.4 %/decade,
   p = 0.056) than in summer (JJA: +0.9 %/decade, 95% CI −0.3 to
   +2.2 %/decade, p = 0.13); neither seasonal trend alone reaches
   5% significance.
3. **Recent years dominate the wet extreme.** The wettest year in the
   record is 2024 (440 mm), and the three wettest years (2020, 2023,
   2024) all fall in the 2020s; the driest year is 1987 (366 mm).

![Annual time series](figures/fig2_annual_timeseries.png)

![Annual precipitation map](figures/fig1_annual_precip_map.png)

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
