"""Presentation of stock around its doctrine target, including overstock."""

from math import isfinite

import pandas as pd

from ui.i18n import translate_text
from settings_service import SettingsService


def stock_target_band(percentage: float | None) -> str | None:
    """Classify a known percentage without treating missing data as zero."""
    if percentage is None or pd.isna(percentage) or not isfinite(percentage):
        return None
    critical, lower, upper = SettingsService().pricer_stock_bands
    if percentage < critical:
        return "critical"
    if percentage < lower:
        return "understocked"
    if percentage <= upper:
        return "healthy"
    return "overstocked"


def stock_target_label(percentage: float | None, language_code: str) -> str:
    band = stock_target_band(percentage)
    return translate_text(language_code, f"pricer.stock.{band}") if band else ""


def stock_target_style(percentage: float | None) -> str:
    """Use explicit foreground/background pairs readable in either app theme."""
    band = stock_target_band(percentage)
    if band is None:
        return ""
    color = {"critical": "#991b1b", "understocked": "#9a3412",
             "healthy": "#166534", "overstocked": "#1f0f7d"}[band]
    return f"background-color: {color}; color: #ffffff"


def style_stock_targets(styled):
    """Color percentage and status together; preserve the numeric sort value."""
    def style_row(row):
        style = stock_target_style(row["% of Target"])
        return [style, style]

    return styled.apply(style_row, axis=1, subset=["% of Target", "Stock Status"])
