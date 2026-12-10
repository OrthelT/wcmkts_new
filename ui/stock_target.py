"""Presentation of stock around its doctrine target, including overstock."""

from dataclasses import dataclass
from math import isfinite

import pandas as pd

from ui.i18n import translate_text

# The "% of Target" column shows two decimals. Classify the shown value so a
# cell never reads "80.00%" while carrying the band below 80.
_DISPLAY_DECIMALS = 2


@dataclass(frozen=True)
class StockBands:
    """Stock bands as percents of target, with a colour and icon per band.

    The page builds this from settings.toml ``[pricer]``; colours and icons are
    keyed by band name: critical, understocked, healthy, overstocked.
    """

    critical: float
    lower: float
    upper: float
    colors: dict[str, str]
    icons: dict[str, str]


def stock_target_band(percentage: float | None, bands: StockBands) -> str | None:
    """Classify a known percentage without treating missing data as zero."""
    if percentage is None or pd.isna(percentage) or not isfinite(percentage):
        return None
    percentage = round(percentage, _DISPLAY_DECIMALS)
    if percentage < bands.critical:
        return "critical"
    if percentage < bands.lower:
        return "understocked"
    if percentage <= bands.upper:
        return "healthy"
    return "overstocked"


def stock_target_label(percentage: float | None, language_code: str, bands: StockBands) -> str:
    band = stock_target_band(percentage, bands)
    return translate_text(language_code, f"pricer.stock.{band}") if band else ""


def stock_target_style(percentage: float | None, bands: StockBands) -> str:
    """White text on the band colour, readable in either app theme."""
    band = stock_target_band(percentage, bands)
    if band is None:
        return ""
    return f"background-color: {bands.colors[band]}; color: #ffffff"


def stock_bands_help(bands: StockBands) -> str:
    """Language-independent legend of band ranges and icons."""
    c, lo, up, icon = f"{bands.critical:g}", f"{bands.lower:g}", f"{bands.upper:g}", bands.icons
    return (
        f"<{c}%: {icon['critical']} | {c}–<{lo}%: {icon['understocked']} | "
        f"{lo}–{up}%: {icon['healthy']} | >{up}%: {icon['overstocked']}"
    )


def style_stock_targets(styled, bands: StockBands):
    """Color percentage and status together; preserve the numeric sort value."""
    def style_row(row):
        style = stock_target_style(row["% of Target"], bands)
        return [style, style]

    return styled.apply(style_row, axis=1, subset=["% of Target", "Stock Status"])
