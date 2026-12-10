"""Presentation of stock around its doctrine target, including overstock."""

from math import isfinite

import pandas as pd

from ui.i18n import translate_text

# (critical cutoff, healthy min, healthy max) as percents of target; the page
# reads them from settings.toml via SettingsService.pricer_stock_bands.
StockBands = tuple[float, float, float]

# The "% of Target" column shows two decimals. Classify the shown value so a
# cell never reads "80.00%" while carrying the band below 80.
_DISPLAY_DECIMALS = 2

_BAND_COLORS = {
    "critical": "#991b1b",
    "understocked": "#9a3412",
    "healthy": "#166534",
    "overstocked": "#1f0f7d",
}


def stock_target_band(percentage: float | None, bands: StockBands) -> str | None:
    """Classify a known percentage without treating missing data as zero."""
    if percentage is None or pd.isna(percentage) or not isfinite(percentage):
        return None
    percentage = round(percentage, _DISPLAY_DECIMALS)
    critical, lower, upper = bands
    if percentage < critical:
        return "critical"
    if percentage < lower:
        return "understocked"
    if percentage <= upper:
        return "healthy"
    return "overstocked"


def stock_target_label(percentage: float | None, language_code: str, bands: StockBands) -> str:
    band = stock_target_band(percentage, bands)
    return translate_text(language_code, f"pricer.stock.{band}") if band else ""


def stock_target_style(percentage: float | None, bands: StockBands) -> str:
    """Use explicit foreground/background pairs readable in either app theme."""
    band = stock_target_band(percentage, bands)
    if band is None:
        return ""
    return f"background-color: {_BAND_COLORS[band]}; color: #ffffff"


def style_stock_targets(styled, bands: StockBands):
    """Color percentage and status together; preserve the numeric sort value."""
    def style_row(row):
        style = stock_target_style(row["% of Target"], bands)
        return [style, style]

    return styled.apply(style_row, axis=1, subset=["% of Target", "Stock Status"])
