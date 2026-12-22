"""Shared helpers for the Arctic precipitation project."""
import calendar

import numpy as np
import xarray as xr


def days_in_month(year: int, month: int) -> int:
    """Number of days in a given month (leap years handled)."""
    return calendar.monthrange(year, month)[1]


def area_weighted_mean(da: xr.DataArray, lat_name: str = "latitude",
                       lon_name: str = "longitude") -> xr.DataArray:
    """Cosine-of-latitude area-weighted mean over lat/lon.

    Grid cells shrink toward the pole, so a plain mean overweights high
    latitudes. Weighting by cos(lat) approximates true area weighting on
    a regular lat/lon grid.
    """
    weights = np.cos(np.deg2rad(da[lat_name]))
    return da.weighted(weights).mean(dim=[lat_name, lon_name])


def set_plot_style() -> None:
    """Consistent figure style for all notebooks."""
    import matplotlib.pyplot as plt

    plt.rcParams.update({
        "figure.figsize": (8, 5),
        "figure.dpi": 150,
        "axes.titlesize": 12,
        "axes.labelsize": 11,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "legend.fontsize": 10,
    })
