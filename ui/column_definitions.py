"""
Column Definitions for Streamlit DataFrames

Centralized Streamlit column_config definitions for consistent
DataFrame display across all pages.

These configurations define:
- Column labels and help text
- Data formatting (numbers, percentages, currency)
- Column widths
- Display types (NumberColumn, TextColumn, etc.)

Usage:
    from ui import get_fitting_column_config

    st.dataframe(
        fit_df,
        column_config=get_fitting_column_config(),
        hide_index=True
    )
"""

import streamlit as st

from ui.i18n import translate_text


def get_fitting_column_config(language_code: str = "en") -> dict:
    """
    Get column configuration for fitting detail data display.

    Used when showing individual fit items (modules, hull, ammo).

    Returns:
        Dict of column name -> st.column_config configuration
    """
    return {
        'fit_id': st.column_config.NumberColumn(
            translate_text(language_code, "doctrine_report.column_fit_id"),
            help=translate_text(language_code, "doctrine_report.column_fit_id_help")
        ),
        'ship_name': st.column_config.TextColumn(
            translate_text(language_code, "doctrine_report.column_ship"),
            help=translate_text(language_code, "doctrine_report.column_ship_help"),
        ),
        'type_id': st.column_config.NumberColumn(
            "ID",
            help=translate_text(language_code, "doctrine_report.column_ship_id_help"),
        ),
        'type_name': st.column_config.TextColumn(
            translate_text(language_code, "common.item"),
            help=translate_text(language_code, "low_stock.column_item_help"),
            width="medium"
        ),
        'fit_qty': st.column_config.NumberColumn(
            translate_text(language_code, "doctrine_status.column_qty_per_fit"),
            help=translate_text(language_code, "doctrine_status.column_qty_per_fit_help"),
            width="small"
        ),
        'Fits on Market': st.column_config.NumberColumn(
            translate_text(language_code, "low_stock.column_fits"),
            help=translate_text(language_code, "low_stock.column_fits_help"),
            width="small"
        ),
        'fits_on_mkt': st.column_config.NumberColumn(
            translate_text(language_code, "low_stock.column_fits"),
            help=translate_text(language_code, "low_stock.column_fits_help"),
            width="small"
        ),
        'total_stock': st.column_config.NumberColumn(
            translate_text(language_code, "market_stats.market_stock"),
            help=translate_text(language_code, "doctrine_status.column_total_stock_help"),
            width="small"
        ),
        'price': st.column_config.NumberColumn(
            translate_text(language_code, "common.price"),
            help=translate_text(language_code, "doctrine_report.column_price_help"),
            format="localized"
        ),
        'avg_vol': st.column_config.NumberColumn(
            translate_text(language_code, "low_stock.column_avg_vol"),
            help=translate_text(language_code, "low_stock.column_avg_vol_help"),
            width="small"
        ),
        'days': st.column_config.NumberColumn(
            translate_text(language_code, "low_stock.column_days"),
            help=translate_text(language_code, "low_stock.column_days_help"),
            width="small"
        ),
        'group_name': st.column_config.Column(
            translate_text(language_code, "common.group"),
            help=translate_text(language_code, "low_stock.column_group_help"),
            width="small"
        ),
        'category_id': st.column_config.NumberColumn(
            translate_text(language_code, "doctrine_status.column_category_id"),
            help=translate_text(language_code, "doctrine_status.column_category_id_help"),
            width="small"
        ),
    }


def get_summary_column_config() -> dict:
    """
    Get column configuration for fit summary display.

    Used when showing aggregated fit status (one row per fit).

    Returns:
        Dict of column name -> st.column_config configuration
    """
    return {
        'fit_id': st.column_config.NumberColumn(
            "Fit ID",
            help="WC Doctrine Fit ID",
            width="small"
        ),
        'ship_name': st.column_config.TextColumn(
            "Ship",
            help="Ship name",
            width="medium"
        ),
        'fits': st.column_config.NumberColumn(
            "Fits",
            help="Number of complete fits available",
            width="small"
        ),
        'hulls': st.column_config.NumberColumn(
            "Hulls",
            help="Number of ship hulls in stock",
            width="small"
        ),
        'ship_target': st.column_config.NumberColumn(
            "Target",
            help="Target number of fits to maintain",
            width="small"
        ),
        'target_percentage': st.column_config.ProgressColumn(
            "Status",
            help="Percentage of target achieved",
            min_value=0,
            max_value=100,
            format="%d%%"
        ),
        'total_cost': st.column_config.NumberColumn(
            "Fit Cost",
            help="Total cost of the fit",
            format="localized"
        ),
        'ship_group': st.column_config.TextColumn(
            "Group",
            help="Ship group classification",
            width="small"
        ),
    }


def get_export_column_config() -> dict:
    """
    Get column configuration for export/download views.

    Minimal formatting for clean CSV/data export.

    Returns:
        Dict of column name -> st.column_config configuration
    """
    return {
        'type_name': st.column_config.TextColumn("Type"),
        'type_id': st.column_config.NumberColumn("Type ID"),
        'total_stock': st.column_config.NumberColumn("Stock"),
        'fits_on_mkt': st.column_config.NumberColumn("Fits"),
        'ship_target': st.column_config.NumberColumn("Target"),
    }


def get_import_helper_column_config(
    language_code: str = "en",
    shipping_cost_per_m3: float = 445,
) -> dict:
    """Get column configuration for Import Helper table display."""
    return {
        "type_id": st.column_config.NumberColumn(
            "ID",
            help="EVE type ID.",
            width=40,
        ),
        "type_name": st.column_config.TextColumn(
            translate_text(language_code, "common.item"),
            help=translate_text(language_code, "import_helper.column_item_help"),
        ),
        "price": st.column_config.NumberColumn(
            translate_text(language_code, "common.price"),
            help="Current local market price.",
            format="localized",
        ),
        "rrp": st.column_config.NumberColumn(
            translate_text(language_code, "import_helper.column_rrp"),
            help=translate_text(language_code, "import_helper.column_rrp_help"),
            format="localized",
        ),
        "jita_sell_price": st.column_config.NumberColumn(
            translate_text(language_code, "import_helper.column_jita_sell"),
            help=translate_text(language_code, "import_helper.column_jita_sell_help"),
            format="localized",
        ),
        "jita_buy_price": st.column_config.NumberColumn(
            translate_text(language_code, "import_helper.column_jita_buy"),
            help=translate_text(language_code, "import_helper.column_jita_buy_help"),
            format="localized",
        ),
        "shipping_cost": st.column_config.NumberColumn(
            translate_text(language_code, "import_helper.column_shipping"),
            help=translate_text(
                language_code,
                "import_helper.column_shipping_help",
                shipping_cost_per_m3=shipping_cost_per_m3,
            ),
            format="localized",
        ),
        "profit_jita_sell_30d": st.column_config.NumberColumn(
            translate_text(language_code, "import_helper.column_profit_30d"),
            help=translate_text(language_code, "import_helper.column_profit_30d_help"),
            format="compact",
            width=50,
        ),
        "turnover_30d": st.column_config.NumberColumn(
            translate_text(language_code, "import_helper.column_turnover_30d"),
            help=translate_text(language_code, "import_helper.column_turnover_30d_help"),
            format="compact",
            width="small",
        ),
        "volume_30d": st.column_config.NumberColumn(
            translate_text(language_code, "import_helper.column_volume_30d"),
            help=translate_text(language_code, "import_helper.column_volume_30d_help"),
            format="localized",
            width="small",
        ),
        "capital_utilis": st.column_config.NumberColumn(
            translate_text(language_code, "import_helper.column_capital_utilis"),
            help=translate_text(language_code, "import_helper.column_capital_utilis_help"),
            format="percent",
            width="small",
        ),
    }


def get_market_comparison_column_config(
    language_code: str = "en",
    price_format: str = "%,.2f",
) -> dict:
    """Get column configuration for market comparison tables.

    Args:
        price_format: Number format for price columns.
            "%,.2f" for localized (comma-separated), "compact" for abbreviated.
    """
    return {
        "image_url": st.column_config.ImageColumn(
            "",
            width=30,
        ),
        "type_name": st.column_config.TextColumn(
            translate_text(language_code, "common.item"),

        ),
        "current_sell_price": st.column_config.NumberColumn(
            translate_text(language_code, "market_stats.sell_price"),
            format=price_format,
            width=65,
        ),
        "order_volume": st.column_config.NumberColumn(
            translate_text(language_code, "market_stats.market_stock"),
            format="compact",
            width=50,
        ),
        "jita_sell_price": st.column_config.NumberColumn(
            translate_text(language_code, "import_helper.column_jita_sell"),
            format=price_format,
            width=65,
        ),
        "jita_buy_price": st.column_config.NumberColumn(
            translate_text(language_code, "import_helper.column_jita_buy"),
            format=price_format,
            width=65,
        ),
        "pct_diff_vs_jita_sell": st.column_config.NumberColumn(
            translate_text(language_code, "market_stats.delta_vs_jita_sell_column"),
            format="%.2f%%",
            width=60,
        ),
    }


def get_doctrine_ships_column_config(language_code: str = "en") -> dict:
    """Get column configuration for the dashboard doctrine ships table."""
    return {
        "fit_id": st.column_config.NumberColumn(
            translate_text(language_code, "doctrine_report.fit_id"),
            width=25,
            alignment="center",
        ),
        "image_url": st.column_config.ImageColumn(
            "",
            alignment="center",
        ),
        "type_name": st.column_config.TextColumn(
            translate_text(language_code, "common.item"),
        ),
        "target_pct": st.column_config.ProgressColumn(
            translate_text(language_code, "dashboard.column_target_pct"),
            min_value=0,
            max_value=100,
            format="%d%%",
        ),
        "order_volume": st.column_config.NumberColumn(
            translate_text(language_code, "dashboard.column_ship_hulls"),
            format="compact",
        ),
        "fits_on_mkt": st.column_config.NumberColumn(
            translate_text(language_code, "dashboard.column_fits_available"),
        ),
        "ship_target": st.column_config.NumberColumn(
            translate_text(language_code, "dashboard.column_target"),
        ),
        "current_sell_price": st.column_config.NumberColumn(
            translate_text(language_code, "market_stats.sell_price"),
            format="compact",
        ),
        "jita_sell_price": st.column_config.NumberColumn(
            translate_text(language_code, "import_helper.column_jita_sell"),
            format="compact",
        ),
    }


def get_doctrine_modules_column_config(language_code: str = "en") -> dict:
    """Get column configuration for the dashboard doctrine modules table."""
    return {
        "type_id": st.column_config.NumberColumn(
            "ID",
            width=35,
            alignment="center",
        ),
        "image_url": st.column_config.ImageColumn(
            "",
            alignment="center",

        ),
        "type_name": st.column_config.TextColumn(
            translate_text(language_code, "common.item"),
        ),
        "target_pct": st.column_config.ProgressColumn(
            translate_text(language_code, "dashboard.column_target_pct"),
            help="Worst-case target % across all fits containing this module",
            min_value=0,
            max_value=100,
            format="%d%%",
        ),
        "order_volume": st.column_config.NumberColumn(
            translate_text(language_code, "market_stats.market_stock"),
            format="compact",
        ),
        "fits_on_mkt": st.column_config.NumberColumn(
            translate_text(language_code, "dashboard.column_fits"),
            help="Complete fits the current module stock can supply (worst case across fits)",
        ),
        "qty_needed": st.column_config.NumberColumn(
            translate_text(language_code, "dashboard.column_qty_needed"),
            help="Per-worst-fit shortfall (max across fits, not total fleet demand)",
            format="compact",
            width=50,
        ),
        "current_sell_price": st.column_config.NumberColumn(
            translate_text(language_code, "market_stats.sell_price"),
            format="compact",
        ),
        "jita_sell_price": st.column_config.NumberColumn(
            translate_text(language_code, "import_helper.column_jita_sell"),
            format="compact",
        ),
        "jita_buy_price": st.column_config.NumberColumn(
            translate_text(language_code, "import_helper.column_jita_buy"),
            format="compact",
        ),
        "pct_diff_vs_jita_sell": st.column_config.NumberColumn(
            translate_text(language_code, "market_stats.delta_vs_jita_sell_column"),
            format="%.2f%%",
        ),
    }


def get_low_stock_column_config(language_code: str = "en") -> dict:
    """Get column configuration for the Low Stock page table."""
    return {
        "select": st.column_config.CheckboxColumn(
            translate_text(language_code, "common.select"),
            help=translate_text(language_code, "low_stock.column_select_help"),
            default=False,
            width="small",
        ),
        "type_id": st.column_config.NumberColumn(
            "ID",
            help="Type ID of the item",
        ),
        "type_name": st.column_config.TextColumn(
            translate_text(language_code, "common.item"),
            help=translate_text(language_code, "low_stock.column_item_help"),
            width="medium",
        ),
        "total_volume_remain": st.column_config.NumberColumn(
            translate_text(language_code, "low_stock.column_volume_remaining"),
            format="localized",
            help=translate_text(language_code, "low_stock.column_volume_remaining_help"),
            width="small",
        ),
        "fits_on_mkt": st.column_config.NumberColumn(
            translate_text(language_code, "low_stock.column_fits"),
            format="localized",
            help=translate_text(language_code, "low_stock.column_fits_help"),
            width="small",
        ),
        "price": st.column_config.NumberColumn(
            translate_text(language_code, "common.price"),
            format="localized",
            help="Lowest 5-percentile price of current sell orders",
        ),
        "days_remaining": st.column_config.NumberColumn(
            translate_text(language_code, "low_stock.column_days"),
            format="%.1f",
            help=translate_text(language_code, "low_stock.column_days_help"),
            width="small",
        ),
        "avg_volume": st.column_config.NumberColumn(
            translate_text(language_code, "low_stock.column_avg_vol"),
            format="%.1f",
            help=translate_text(language_code, "low_stock.column_avg_vol_help"),
            width="small",
        ),
        "ships": st.column_config.ListColumn(
            translate_text(language_code, "low_stock.column_used_in_fits"),
            help=translate_text(language_code, "low_stock.column_used_in_fits_help"),
            width="large",
        ),
        "category_name": st.column_config.TextColumn(
            translate_text(language_code, "common.category"),
            help=translate_text(language_code, "low_stock.column_category_help"),
        ),
        "group_name": st.column_config.TextColumn(
            translate_text(language_code, "common.group"),
            help=translate_text(language_code, "low_stock.column_group_help"),
        ),
    }


def get_builder_helper_column_config(language_code: str = "en") -> dict:
    """Get column configuration for Builder Helper table display."""
    return {
        "select": st.column_config.CheckboxColumn(
            translate_text(language_code, "common.select"),
            help=translate_text(language_code, "builder_helper.column_select_help"),
            default=False,
            width="small",
            pinned=True,
        ),
        "type_id": st.column_config.NumberColumn(
            "ID",
            format="%d",
            width=50,
        ),
        "item_name": st.column_config.TextColumn(
            translate_text(language_code, "builder_helper.column_item_name"),
            help=translate_text(language_code, "builder_helper.column_item_name_help"),
        ),
        "category": st.column_config.TextColumn(
            translate_text(language_code, "builder_helper.column_category"),
            help=translate_text(language_code, "builder_helper.column_category_help"),
        ),
        "group": st.column_config.TextColumn(
            translate_text(language_code, "builder_helper.column_group"),
            help=translate_text(language_code, "builder_helper.column_group_help"),
        ),
        "market_sell_price": st.column_config.NumberColumn(
            translate_text(language_code, "builder_helper.column_market_sell_price"),
            help=translate_text(language_code, "builder_helper.column_market_sell_price_help"),
            format="localized",
        ),
        "jita_sell_price": st.column_config.NumberColumn(
            translate_text(language_code, "builder_helper.column_jita_sell_price"),
            help=translate_text(language_code, "builder_helper.column_jita_sell_price_help"),
            format="localized",
        ),
        "build_cost": st.column_config.NumberColumn(
            translate_text(language_code, "builder_helper.column_build_cost"),
            help=translate_text(language_code, "builder_helper.column_build_cost_help"),
            format="localized",
        ),
        "cap_utils": st.column_config.NumberColumn(
            translate_text(language_code, "builder_helper.column_cap_utils"),
            help=translate_text(language_code, "builder_helper.column_cap_utils_help"),
            format="percent",
        ),
        "isk_per_hour": st.column_config.NumberColumn(
            translate_text(language_code, "builder_helper.column_isk_per_hour"),
            help=translate_text(language_code, "builder_helper.column_isk_per_hour_help"),
            format="compact",
        ),

        "profit_30d": st.column_config.NumberColumn(
            translate_text(language_code, "builder_helper.column_profit_30d"),
            help=translate_text(language_code, "builder_helper.column_profit_30d_help"),
            format="compact",
        ),
        "turnover_30d": st.column_config.NumberColumn(
            translate_text(language_code, "builder_helper.column_turnover_30d"),
            help=translate_text(language_code, "builder_helper.column_turnover_30d_help"),
            format="compact",
        ),
        "volume_30d": st.column_config.NumberColumn(
            translate_text(language_code, "builder_helper.column_volume_30d"),
            help=translate_text(language_code, "builder_helper.column_volume_30d_help"),
            format="localized",
        ),
        "current_stock": st.column_config.NumberColumn(
            translate_text(language_code, "builder_helper.column_current_stock"),
            help=translate_text(language_code, "builder_helper.column_current_stock_help"),
            format="localized",
        ),
        "days": st.column_config.NumberColumn(
            translate_text(language_code, "builder_helper.column_days"),
            help=translate_text(language_code, "builder_helper.column_days_help"),
            format="%.1f",
        ),
        "target_qty": st.column_config.NumberColumn(
            translate_text(language_code, "builder_helper.column_target_qty"),
            help=translate_text(language_code, "builder_helper.column_target_qty_help"),
            format="localized",
        ),
        "need": st.column_config.NumberColumn(
            translate_text(language_code, "builder_helper.column_need"),
            help=translate_text(language_code, "builder_helper.column_need_help"),
            format="localized",
        ),
    }


def _fit_counts_column(language_code: str):
    return st.column_config.TextColumn(
        translate_text(language_code, "hit_list.column_fit_counts"),
        help=translate_text(language_code, "hit_list.column_fit_counts_help"),
        width=180,
    )


def get_hit_list_column_config(
    language_code: str = "en",
    coverage_days: int = 14,
    stock_bands_help: str | None = None,
) -> dict:
    """Get column configuration for the Hit List items table.

    ``stock_bands_help`` is the band legend from ``ui.stock_target``; it is
    built from settings.toml, so it is passed in instead of translated.
    """
    days = f"{coverage_days:g}"
    return {
        "icon": st.column_config.ImageColumn("", width=40, pinned=True),
        "type_name": st.column_config.TextColumn(
            translate_text(language_code, "common.item"),
            width=180,
            pinned=True,
        ),
        "status": st.column_config.TextColumn(
            "",
            help=stock_bands_help,
            width=40,
        ),
        "target_pct": st.column_config.ProgressColumn(
            translate_text(language_code, "hit_list.column_target_pct"),
            help=translate_text(language_code, "hit_list.column_target_pct_help"),
            format="%.0f%%",
            min_value=0,
            max_value=100,
            width="small",
            # Neutral: the status icon beside it carries the stock band.
            color="gray",
        ),
        "stock": st.column_config.NumberColumn(
            translate_text(language_code, "hit_list.column_stock"),
            help=translate_text(language_code, "hit_list.column_stock_help"),
            format="localized",
            width="small",
        ),
        "target_qty": st.column_config.NumberColumn(
            translate_text(language_code, "hit_list.column_target"),
            help=translate_text(language_code, "hit_list.column_target_help"),
            format="localized",
            width="small",
        ),
        "fit_counts": _fit_counts_column(language_code),
        "buy_qty": st.column_config.NumberColumn(
            translate_text(language_code, "hit_list.column_selected"),
            help=translate_text(language_code, "hit_list.column_selected_help"),
            format="localized",
            width=82,
        ),
        "need_target": st.column_config.NumberColumn(
            translate_text(language_code, "hit_list.column_need_target"),
            help=translate_text(language_code, "hit_list.column_need_target_help"),
            format="localized",
            width=80,
        ),
        "days_remaining": st.column_config.NumberColumn(
            translate_text(language_code, "hit_list.column_days"),
            help=translate_text(language_code, "hit_list.column_days_help"),
            format="%.1f",
            width="small",
        ),
        "need_coverage": st.column_config.NumberColumn(
            translate_text(language_code, "hit_list.column_need_coverage", days=days),
            help=translate_text(language_code, "hit_list.column_need_coverage_help", days=days),
            format="localized",
            width=98,
        ),
        "ships": st.column_config.ListColumn(
            translate_text(language_code, "hit_list.column_ships"),
            help=translate_text(language_code, "hit_list.column_ships_help"),
            width="large",
        ),
    }


def get_hit_list_fit_column_config(language_code: str = "en") -> dict:
    """Get column configuration for the Hit List fit breakdown table."""
    return {
        "type_name": st.column_config.TextColumn(
            translate_text(language_code, "common.item"),
            width="medium",
            pinned=True,
        ),
        "ship_icon": st.column_config.ImageColumn("", width=40),
        "ship_name": st.column_config.TextColumn(
            translate_text(language_code, "hit_list.column_ship"),
        ),
        "fit_name": st.column_config.TextColumn(
            translate_text(language_code, "hit_list.column_fit"),
            width="medium",
        ),
        "doctrines": st.column_config.TextColumn(
            translate_text(language_code, "hit_list.column_doctrines"),
            width="medium",
        ),
        "fit_qty": st.column_config.NumberColumn(
            translate_text(language_code, "hit_list.column_fit_qty"),
            help=translate_text(language_code, "hit_list.column_fit_qty_help"),
            format="localized",
        ),
        "fit_counts": _fit_counts_column(language_code),
        "fits_supplied": st.column_config.NumberColumn(
            translate_text(language_code, "hit_list.column_fits_supplied"),
            help=translate_text(language_code, "hit_list.column_fits_supplied_help"),
            format="localized",
        ),
        "cover_pct": st.column_config.ProgressColumn(
            translate_text(language_code, "hit_list.column_cover_pct"),
            help=translate_text(language_code, "hit_list.column_cover_pct_help"),
            format="%.0f%%",
            min_value=0,
            max_value=100,
            color="auto",
        ),
    }
