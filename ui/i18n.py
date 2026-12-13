"""
UI Translation Helpers

Keeps lightweight frontend copy translations in one place.
"""

from typing import Final

from settings_service import SettingsService

DEFAULT_LANGUAGE: Final = SettingsService().default_language

LANGUAGE_OPTIONS: Final[dict[str, str]] = {
    "en": "🇬🇧 EN",
    "zh": "🇨🇳 CN",
    "de": "🇩🇪 DE",
    "fr": "🇫🇷 FR",
    "ru": "🇷🇺 RU",
    "es": "🇪🇸 ES",
    "ja": "🇯🇵 JP",
    "ko": "🇰🇷 KR",
}

TRANSLATIONS: Final[dict[str, dict[str, str]]] = {
    "en": {
        "pricer.stock.status": "Stock Status",
        "pricer.stock.critical": "Critically low",
        "pricer.stock.understocked": "Understocked",
        "pricer.stock.healthy": "Healthy",
        "app.page_title": "WinterCo Markets",
        "app.language_label": "Language",
        "nav.section.market_stats": "Market Stats",
        "nav.section.analysis_tools": "Analysis Tools",
        "nav.section.data": "Data",
        "nav.page.market_stats": "📈Market Stats",
        "nav.page.low_stock": "⚠️Low Stock",
        "nav.page.hit_list": "🎯Hit List",
        "nav.page.import_helper": "📦Import Helper",
        "nav.page.builder_helper": "🔨Builder Helper",
        "nav.page.doctrine_status": "⚔️Doctrine Status",
        "nav.page.doctrine_report": "📝Doctrine Report",
        "nav.page.build_costs": "🏗️Build Costs",
        "nav.page.pricer": "🏷️Pricer",
        "nav.page.downloads": "📥Downloads",
        "nav.page.market_dashboard": "📊 Dashboard",
        "dashboard.title": "{market_name} Market Dashboard",
        "dashboard.market_overview": "Market Overview",
        "dashboard.commodity_tables": "Commodity Tables",
        "dashboard.market_activity": "Market Activity",
        "dashboard.kpi_total_market_value": "Total Market Value",
        "dashboard.kpi_active_sell_orders": "Active Sell Orders",
        "dashboard.kpi_active_buy_orders": "Active Buy Orders",
        "dashboard.kpi_items_listed": "Items Listed",
        "dashboard.kpi_last_updated": "Last Updated",
        "dashboard.doctrine_ships": "Doctrine Ships \u2014 Stock vs Targets",
        "dashboard.popular_modules": "Popular Modules \u2014 Demand & Pricing",
        "dashboard.column_target": "Target",
        "dashboard.column_ship_hulls": "Ship Hulls",
        "dashboard.column_fits_available": "Fits Avail",
        "dashboard.column_status": "Status",
        "dashboard.column_target_pct": "% Fits Target",
        "dashboard.column_qty_needed": "Need",
        "dashboard.column_fits": "Fits",
        "dashboard.doctrine_modules": "Doctrine Modules \u2014 Stock & Targets",
        "dashboard.filter_label": "Filter",
        "dashboard.filter_low_stock": "Low Stock",
        "dashboard.filter_all": "All",
        "dashboard.filter_showing": "Showing:",
        "dashboard.shortcut_key": "Row buttons: {market_icon} opens {market_stats} | {doctrine_icon} opens {doctrine_status}",
        "doctrine_status.module_filter_banner": "Showing fits that use **{module_name}** ({fit_count} fits)",
        "nav.back_to_dashboard": "← Dashboard",
        "doctrine_status.ship_filter_banner": "Showing **{ship_name}** ({fit_count} fits)",
        "doctrine_status.show_all_fits": "✕ Show all fits",
        "doctrine_status.module_filter_unavailable": "No fit information available for module ID {module_id}. The module filter cannot be applied.",
        "doctrine_status.title": "{market_name} Doctrine Status",
        "doctrine_status.tab_market_stock": "Market Stock",
        "doctrine_status.tab_fit_details": "Fit Details",
        "doctrine_status.show_fit_details": "Show Fit Details",
        "doctrine_status.low_stock_modules": "Low Stock Modules",
        "doctrine_status.no_fits": "No doctrine fits found in the database.",
        "doctrine_report.subtitle": "{market_name} Market Status By Fleet Doctrine",
        "doctrine_report.no_data": "No data to display",
        "doctrine_report.metric_total_fits": "Total Fits Available",
        "doctrine_report.metric_total_hulls": "Total Hulls",
        "doctrine_report.metric_avg_target_pct": "Avg Target %",
        "doctrine_report.role_dps": "💥 **DPS** - Primary DPS Ships",
        "doctrine_report.role_logi": "🏥 **Logi** - Logistics Ships",
        "doctrine_report.role_links": "📡 **Links** - Command Ships",
        "doctrine_report.role_support": "🛠️ **Support** - EWAR, Tackle & Other Support Ships",
        "doctrine_report.stock_status": "Stock Status",
        "doctrine_report.stock_status_summary": (
            "*Summary of the stock status of the three lowest stock modules for each ship in the "
            "selected doctrine. Numbers in parentheses represent the number of fits that can be "
            "supported with the current stock of the item. Use the checkboxes to select items for "
            "export to a CSV file.*"
        ),
        "doctrine_report.fit_id": "Fit ID",
        "doctrine_report.target": "Target",
        "doctrine_report.no_target_found": "No target found for this fit",
        "doctrine_report.equivalent_stock_caption": "🔄 Stock includes equivalent modules",
        "doctrine_report.no_fits": "No doctrine fits found in the database.",
        "doctrine_report.select_doctrine": "Select a doctrine",
        "doctrine_report.target_multiplier": "Target Multiplier",
        "doctrine_report.target_multiplier_help": (
            "This multiplier is applied to the target value for each fit. It is used to make the "
            "target more or less aggressive. The default value is 1.0."
        ),
        "doctrine_report.current_target_multiplier": "Current Target Multiplier: {value}",
        "doctrine_report.ship_image_not_available": "🚀 Ship Image Not Available",
        "doctrine_report.doctrine_id": "Doctrine ID: {doctrine_id}",
        "doctrine_report.selected_items": "Selected Items",
        "doctrine_report.modules_label": "Modules:",
        "doctrine_report.no_items_selected": "No items selected",
        "doctrine_report.export_options": "Export Options",
        "doctrine_report.download_csv": "📥 Download CSV",
        "doctrine_report.clear_selection": "🗑️ Clear Selection",
        "doctrine_report.column_target_pct": "Target %",
        "doctrine_report.column_target": "Target",
        "doctrine_report.column_target_help": "Number of fits required for stock.",
        "doctrine_report.column_daily_sales": "Daily Sales",
        "doctrine_report.column_daily_sales_help": "Average daily sales over the last 30 days.",
        "doctrine_report.column_group_help": "Ship group.",
        "doctrine_report.column_ship": "Ship",
        "doctrine_report.column_ship_help": "Ship name.",
        "doctrine_report.column_ship_id_help": "Ship type ID.",
        "doctrine_report.column_fit_id": "Fit ID",
        "doctrine_report.column_fit_id_help": "Doctrine fit ID.",
        "doctrine_report.column_price_help": "Price of the ship.",
        "doctrine_report.column_total_cost": "Total Cost",
        "doctrine_report.column_total_cost_help": "Total cost of the fit.",
        "common.market_hub": "Market Hub",
        "common.select": "Select",
        "common.item": "Item",
        "common.category": "Category",
        "common.group": "Group",
        "common.price": "Price",
        "low_stock.title": "{market_name} Low Stock Tool",
        "low_stock.description": (
            "This page shows items that are running low on the market. "
            "The **Days Remaining** column shows how many days of sales can be sustained "
            "by the current stock based on historical average sales. Items with fewer days "
            "remaining need attention. The **Used In Fits** column shows the doctrine ships "
            "that use the item, if any, and the number of fits the current market stock can support."
        ),
        "low_stock.filters_header": "Filters",
        "low_stock.filters_help": "Use the filters below to customize your view of low stock items.",
        "low_stock.item_type_filters": "Item Type Filters",
        "low_stock.doctrine_only": "Doctrine Items Only",
        "low_stock.doctrine_only_help": "Show only items that are used in a doctrine fit.",
        "low_stock.tech2_only": "Tech II Items Only",
        "low_stock.tech2_only_help": "Show only Tech II items (metaGroupID=2).",
        "low_stock.faction_only": "Faction Items Only",
        "low_stock.faction_only_help": "Show only faction items (metaGroupID=4).",
        "low_stock.category_filter": "Category Filter",
        "low_stock.select_categories": "Select Categories",
        "low_stock.select_categories_help": "Select one or more categories to filter the data.",
        "low_stock.doctrine_fit_filter": "Doctrine/Fit Filter",
        "low_stock.select_doctrine": "Select Doctrine",
        "low_stock.select_doctrine_help": "Filter to show only items from a specific doctrine.",
        "low_stock.select_fit": "Select Fit",
        "low_stock.select_fit_help": "Filter to show only items from a specific fit.",
        "low_stock.days_filter": "Days Remaining Filter",
        "low_stock.max_days_remaining": "Maximum Days Remaining",
        "low_stock.max_days_remaining_help": (
            "Show only items with days remaining less than or equal to this value."
        ),
        "low_stock.show_zero_volume_items": "Show 0 Volume Items",
        "low_stock.show_zero_volume_items_help": (
            "Include items whose 30-day average volume is zero."
        ),
        "low_stock.metric_critical": "Critical Items (≤3 days)",
        "low_stock.metric_low": "Low Stock Items (3-7 days)",
        "low_stock.metric_total": "Total Filtered Items",
        "low_stock.subheader_fit": "Low Stock: {ship_name}",
        "low_stock.subheader_doctrine": "Low Stock: {doctrine_name}",
        "low_stock.subheader_all": "Low Stock Items",
        "low_stock.column_select_help": "Check items you want to include in the CSV download.",
        "low_stock.column_item_help": "Name of the item.",
        "low_stock.column_volume_remaining": "Remaining",
        "low_stock.column_volume_remaining_help": "Total items currently available on the market.",
        "low_stock.column_fits": "Fits",
        "low_stock.column_fits_help": "Total fits that can be built from the stock of this item.",
        "low_stock.column_days": "Days",
        "low_stock.column_days_help": "Days of stock remaining based on historical average sales.",
        "low_stock.column_avg_vol": "Avg Vol",
        "low_stock.column_avg_vol_help": "Average daily volume over the last 30 days.",
        "low_stock.column_used_in_fits": "Used In Fits",
        "low_stock.column_used_in_fits_help": "Doctrine ships that use this item.",
        "low_stock.column_category_help": "Category of the item.",
        "low_stock.column_group_help": "Group of the item.",
        "low_stock.export_header": "Export selected items",
        "low_stock.reset_selections": "Reset selections",
        "low_stock.reset_selections_help": "Clear all ticked rows and the export below.",
        "low_stock.export_no_selection": "Select one or more rows to enable export.",
        "low_stock.export_qty_caption": (
            "Quantities restock each item to {days} days of stock "
            "(avg daily volume × {days} − current stock)."
        ),
        "low_stock.chart_section": "Days Remaining by Item",
        "low_stock.chart_title": "Days of Stock Remaining",
        "low_stock.chart_days_label": "Days Remaining",
        "low_stock.chart_critical_level": "Critical Level (3 days)",
        "import_helper.title": "{market_name} Import Helper",
        "import_helper.description": (
            "Discover items where the local market price sits well above Jita sell. "
            "30D Profit uses `(Local Price - Jita Sell) * 30D Volume`, "
            "RRP uses `Jita Sell * (1 + Markup Margin)`, and Cap Utilis uses "
            "`((Local Price - Jita Sell) - Shipping Cost) / Jita Sell`."
        ),
        "import_helper.caption_green": "Green",
        "import_helper.caption_grey": "Grey",
        "import_helper.caption_estimated_price": (
            "{color_label} cells show estimated local prices at 140% of Jita sell "
            "(no local sell orders)"
        ),
        "import_helper.caption_floored_volume": (
            "{color_label} cells show 30D volume floored to 0.5 (insufficient history)"
        ),
        "import_helper.filters_header": "Filters",
        "import_helper.categories": "Categories",
        "import_helper.categories_help": "Limit the table to one or more item categories.",
        "import_helper.search_items": "Search Items",
        "import_helper.search_items_help": "Case-insensitive name filter.",
        "import_helper.profitable_only": "Positive Profit Only",
        "import_helper.profitable_only_help": (
            "Hide items where the local market price is not above Jita sell."
        ),
        "import_helper.min_capital_utilis": "Minimum Capital Utilis",
        "import_helper.min_capital_utilis_help": (
            "0.10 means at least 10% capital utilisation after shipping."
        ),
        "import_helper.min_turnover_30d": "Minimum 30D Turnover",
        "import_helper.min_turnover_30d_help": "Hide items whose 30D Turnover is below this value.",
        "import_helper.shipping_cost_per_m3": "Shipping Cost per m3",
        "import_helper.shipping_cost_per_m3_help": (
            "Used to calculate shipping cost. The default value comes from settings.toml."
        ),
        "import_helper.markup_margin": "Markup Margin",
        "import_helper.markup_margin_help": "Used for RRP. 0.20 means 20% above Jita sell.",
        "import_helper.metric_total_items": "Total Items",
        "import_helper.metric_profitable_items": "Positive Profit Items",
        "import_helper.metric_avg_capital_utilis": "Avg Capital Utilis",
        "import_helper.column_item_help": "Localized item name when available.",
        "import_helper.column_rrp_help": "Recommended retail price based on Jita sell and markup.",
        "import_helper.column_jita_sell_help": "Jita sell percentile price.",
        "import_helper.column_jita_buy_help": "Jita buy percentile price.",
        "import_helper.column_shipping_help": (
            "Calculated as item size in m3 multiplied by {shipping_cost_per_m3}."
        ),
        "import_helper.column_profit_30d_help": (
            "Calculated as (local price - Jita sell price) multiplied by traded volume over 30 days."
        ),
        "import_helper.column_turnover_30d_help": "30-day traded volume multiplied by Jita sell price.",
        "import_helper.column_volume_30d_help": "Total traded volume over the past 30 days.",
        "import_helper.column_capital_utilis_help": (
            "Calculated as ((local price - Jita sell price) - shipping cost) divided by Jita sell."
        ),
        "import_helper.column_rrp": "RRP",
        "import_helper.column_jita_sell": "Jita Sell",
        "import_helper.column_jita_buy": "Jita Buy",
        "import_helper.column_shipping": "Shipping",
        "import_helper.column_profit_30d": "30D Profit",
        "import_helper.column_turnover_30d": "30D Turnover",
        "import_helper.column_volume_30d": "30D Volume",
        "import_helper.column_capital_utilis": "Cap Utilis",
        "builder_helper.title": "Builder Helper",
        "builder_helper.description": (
            "Quickly locate high profit products in nullsec market\n\n"
            "Manufacture cost vs. market price analysis for a fixed list of items. "
            "Build costs are read from the locally synced builder-cost catalog. "
            "ISK/Hour = (Market Sell − Build Cost) ÷ Build Time × 3600."
        ),
        "builder_helper.filters_header": "Filters",
        "builder_helper.categories": "Categories",
        "builder_helper.categories_help": "Limit the table to one or more item categories.",
        "builder_helper.search_items": "Search Items",
        "builder_helper.search_items_help": "Case-insensitive item name filter.",
        "builder_helper.loading": "Loading builder data…",
        "builder_helper.error_loading_data": "Failed to load builder data. Check local database availability and try refreshing.",
        "builder_helper.no_data": "No builder data available.",
        "builder_helper.price_basis_label": "Profitability based on",
        "builder_helper.price_basis_avg": "30-day Avg Price",
        "builder_helper.price_basis_current": "Current Price",
        "builder_helper.metric_items": "Items",
        "builder_helper.metric_with_build_cost": "With Build Cost",
        "builder_helper.metric_profitable": "Profitable (vs local sell)",
        "builder_helper.column_item_name": "Item Name",
        "builder_helper.column_item_name_help": "Type name of the item.",
        "builder_helper.column_category": "Category",
        "builder_helper.column_category_help": "Item category.",
        "builder_helper.column_group": "Group",
        "builder_helper.column_group_help": "Item group.",
        "builder_helper.column_market_sell_price": "Market Sell",
        "builder_helper.column_market_sell_price_help": "Lowest sell price on the local market (4-HWWF). Falls back to Jita × 1.4 if no local orders.",
        "builder_helper.column_jita_sell_price": "Jita Sell",
        "builder_helper.column_jita_sell_price_help": "Jita sell price (Fuzzwork).",
        "builder_helper.column_build_cost": "Build Cost",
        "builder_helper.column_build_cost_help": "Total manufacture cost per unit from the stored builder-cost catalog (ME10/TE10, Sotiyo, Null-sec).",
        "builder_helper.column_cap_utils": "Cap Utils",
        "builder_helper.column_cap_utils_help": "(Market Sell − Build Cost) ÷ Build Cost",
        "builder_helper.column_isk_per_hour": "ISK/Hour",
        "builder_helper.column_isk_per_hour_help": "(Market Sell − Build Cost) ÷ Build Time × 3600.",
        "builder_helper.column_profit_30d": "30D Profit",
        "builder_helper.column_profit_30d_help": "(Market Sell − Build Cost) × 30D Volume",
        "builder_helper.column_turnover_30d": "30D Turnover",
        "builder_helper.column_turnover_30d_help": "Jita Sell × 30D Volume",
        "builder_helper.column_volume_30d": "30D Volume",
        "builder_helper.column_volume_30d_help": "Total traded volume over the past 30 days.",
        "builder_helper.footer": "Build costs come from the synced builder-cost catalog — Sotiyo / Null-sec / system cost bonus −50% / mfg index 3% / no facility tax. ME and runs vary by item tier (T1: ME10 / 10 runs; T2 modules/drones/charges: ME0–4 / 5–10 runs; T2 ships: ME3 / 3 runs). Market Sell falls back to Jita × 1.4 when no local sell orders exist.",
        "builder_helper.column_select_help": "Tick to add this item to the export list below.",
        "builder_helper.column_current_stock": "Stock",
        "builder_helper.column_current_stock_help": "Units currently available on the local market.",
        "builder_helper.column_days": "Days",
        "builder_helper.column_days_help": "Days of stock remaining (current stock ÷ 30-day average daily volume). Blank when there are no recent sales.",
        "builder_helper.column_target_qty": "Target",
        "builder_helper.column_target_qty_help": "Total doctrine demand for this item: MAX(fit qty × ship target) across the fits that use it. 0 if not a doctrine item.",
        "builder_helper.column_need": "Need",
        "builder_helper.column_need_help": "Suggested build quantity. Doctrine items short of target: target − stock. Other items: enough to cover the min-days threshold. Otherwise 0.",
        "builder_helper.min_days": "Min Days of Stock",
        "builder_helper.min_days_help": "Desired days of cover. Sizes 'Need' for non-doctrine items and drives the 'Low stock only' filter.",
        "builder_helper.doctrine_only": "Doctrine items only",
        "builder_helper.doctrine_only_help": "Show only items that are part of a doctrine fit (target > 0).",
        "builder_helper.below_target_only": "Below target only",
        "builder_helper.below_target_only_help": "Show only doctrine items whose current stock is below the doctrine target.",
        "builder_helper.low_stock_only": "Low stock only",
        "builder_helper.low_stock_only_help": "Show only items with fewer than 'Min Days of Stock' days of cover.",
        "builder_helper.export_header": "Export selected items",
        "builder_helper.export_hint": "Tick the Select column to build an export list (paste into EVE Multibuy / JEveAssets).",
        "builder_helper.export_no_selection": "Select one or more rows to enable export.",
        "doctrine_status.logo_not_found": "Logo image not found",
        "doctrine_status.downloads_hint": "Use Downloads page for full data export",
        "doctrine_status.filter_doctrine": "Doctrine",
        "doctrine_status.filter_stock_status": "Stock Status",
        "doctrine_status.filter_ship_group": "Ship Group",
        "doctrine_status.filter_module": "Module or Charge",
        "doctrine_status.no_filtered_fits": "No fits found with the selected filters.",
        "doctrine_status.ship_group_help": "Ship doctrine group.",
        "doctrine_status.image_not_available": "Image not available",
        "doctrine_status.fit_id_label": "ID: {fit_id}",
        "doctrine_status.fit_name_label": "Fit: {fit_name}",
        "doctrine_status.includes_equivalent_modules": "includes equivalent modules",
        "doctrine_status.critical_stock_level": "Critical stock level",
        "doctrine_status.low_stock_help": "Low stock",
        "doctrine_status.view_stock_breakdown": "📋 View stock breakdown",
        "doctrine_status.combined_stock_caption": "Combined stock from equivalent modules:",
        "doctrine_status.combined_total": "Combined Total: {total}",
        "doctrine_status.fit_header": "{ship_name} - Fit {fit_id}",
        "doctrine_status.load_fit_details": "Load Fit Details",
        "doctrine_status.no_fit_details": "No detailed fitting data available for this fit.",
        "doctrine_status.select_all": "📋 Select All",
        "doctrine_status.clear_all": "🗑️ Clear All",
        "doctrine_status.selected_items": "Selected Items",
        "doctrine_status.selected_items_help": "Click the copy icon to copy the selected items to the clipboard in Eve Multibuy/JEve Assets stockpiles format.",
        "doctrine_status.render_market_data": "📊 Render market data for export",
        "doctrine_status.market_data": "Market Data",
        "doctrine_status.market_data_line": "  {name} (Stock: {stock} | Fits: {fits} | Need: {need})",
        "doctrine_status.select_items_for_export": (
            "Select ships and modules to export by checking the boxes next to them."
        ),
        "doctrine_status.column_qty_per_fit": "Qty/Fit",
        "doctrine_status.column_qty_per_fit_help": "Quantity of this item per fit.",
        "doctrine_status.column_total_stock_help": "Total stock of this item.",
        "doctrine_status.column_category_id": "Category ID",
        "doctrine_status.column_category_id_help": "Category ID.",
        "market_stats.title": "Winter Coalition Market Stats - {market_name} Market {header_env}",
        "market_stats.show_all_data": "Show All Data",
        "market_stats.select_category": "Select Category",
        "market_stats.select_item": "Select Item",
        "market_stats.all_sell_orders": "All Sell Orders",
        "market_stats.winter_co_doctrine": "Winter Co. Doctrine",
        "market_stats.category_plural": "{category_name}s",
        "market_stats.thirty_day_market_stats": "30-Day Market Stats (click to collapse)",
        "market_stats.sell_orders_for": "Sell Orders for {name}",
        "market_stats.all_buy_orders": "All Buy Orders",
        "market_stats.buy_orders_for": "Buy Orders for {name}",
        "market_stats.market_value_buy_orders": "Market Value (buy orders)",
        "market_stats.total_buy_orders": "Total Buy Orders",
        "market_stats.no_current_buy_orders": "No current buy orders found for {item_name}",
        "market_stats.no_current_market_orders": "No current market orders found for {item_name}",
        "market_stats.market_history": "Regional Market History - {item_name}",
        "market_stats.price_history": "Price History - {filter_info}",
        "market_stats.expand_market_history_data": "Expand to view Market History Data",
        "market_stats.fitting_data": "Fitting Data",
        "market_stats.update_data": "Update Data",
        "market_stats.next_update_countdown": "Time until next automated update: {minutes} minutes",
        "market_stats.no_new_data": "No new data available.",
        "sync_status.minutes_remaining": "{minutes} minutes remaining until next update",
        "sync_status.minute_remaining": "1 minute remaining until next update",
        "sync_status.awaiting_update": "Awaiting next update…",
        "sync_status.countdown_unavailable": "Update time unavailable",
        "market_stats.downloads_hint": (
            "*Visit the **Downloads** page for market data, doctrine fits, and SDE table exports.*"
        ),
        "market_stats.date_range": "Date Range",
        "market_stats.available_data_range": "Available data range: {start} to {end}",
        "market_stats.days_shown": "Days Shown",
        "market_stats.days_one_year": "1y",
        "market_stats.days_all": "All",
        "market_stats.chart_controls": "Chart Controls",
        "market_stats.moving_average_period": "Moving Average Period",
        "market_stats.moving_average": "Moving Average",
        "market_stats.date_aggregation": "Date Aggregation",
        "market_stats.date_period": "Date Period",
        "market_stats.period_daily": "Daily",
        "market_stats.period_weekly": "Weekly",
        "market_stats.period_monthly": "Monthly",
        "market_stats.period_yearly": "Yearly",
        "market_stats.date": "Date",
        "market_stats.date_help": "Date of the data.",
        "market_stats.isk_volume": "ISK Volume",
        "market_stats.isk_volume_help": "ISK volume of the data.",
        "market_stats.filter_info_window": "Window: {window} | Date Period: {date_period}",
        "market_stats.filter_info_category": " | Category: {category_name}",
        "market_stats.no_market_history_for_category": "No market history data available for category: {category_name}",
        "market_stats.no_market_history": "No market history data available",
        "market_stats.no_market_history_selected_filters": "No market history data available for the selected filters",
        "market_stats.thirty_day_market_stats_with_label": "30-Day Market Stats ({label})",
        "market_stats.insufficient_data": "Insufficient data recorded for this item",
        "market_stats.avg_daily_isk_30d": "Avg Daily ISK (30d)",
        "market_stats.this_week_delta": "{value}% this week",
        "market_stats.avg_daily_items_30d": "Avg Daily Items (30d)",
        "market_stats.total_value_30d": "Total Value (30d)",
        "market_stats.total_volume_30d": "Total Volume (30d)",
        "market_stats.current_market_status": "Current Market Status",
        "market_stats.sell_price": "Sell Price",
        "market_stats.delta_vs_jita": "{value}% Jita",
        "market_stats.jita_sell_price": "Jita Sell Price",
        "market_stats.market_stock": "Stock",
        "market_stats.pill_filter_label": "Category filter",
        "market_stats.pill_all": "All",
        "market_stats.pill_ships": "Ships",
        "market_stats.pill_doctrine_ships": "Doctrine Ships",
        "market_stats.pill_modules": "Modules",
        "market_stats.pill_materials": "Materials",
        "market_stats.mineral_price_comparison": "Basic Minerals",
        "market_stats.isotope_and_fuel_block_comparison": "Isotopes and Fuel Blocks",
        "market_stats.delta_vs_jita_sell_column": "% vs Jita",
        "market_stats.sell_orders_value": "Sell Orders Value",
        "market_stats.total_sell_orders": "Total Sell Orders",
        "market_stats.fits_on_market": "Fits on Market",
        "market_stats.fit_target_delta": (
            "Fit: {fit_id}, Target: {target}, Fits on Market: {fits_on_market}, Delta: {delta}"
        ),
        "market_stats.target_value": "Target: {target}",
        "market_stats.average_price": "Average Price",
        "market_stats.volume": "Volume",
        "market_stats.average_price_7d": "Average Price (7 days)",
        "market_stats.average_volume_7d": "Average Volume (7 days)",
        "market_stats.average_price_30d": "Average Price (30 days)",
        "market_stats.average_volume_30d": "Average Volume (30 days)",
        "market_stats.order_id": "Order ID",
        "market_stats.duration": "Duration",
        "market_stats.issued": "Issued",
        "market_stats.expires": "Expires",
        "pricer.title": "Winter Coalition Pricer",
        "pricer.description": "Price items and fittings using Jita and {market_name} market data.",
        "pricer.input_section": "Input",
        "pricer.input_placeholder": (
            "Paste items here in one of these formats:\n\n"
            "EFT Fitting:\n"
            "[Hurricane, PVP Fit]\n"
            "Damage Control II\n"
            "1600mm Steel Plates II\n"
            "...\n\n"
            "Tab-separated (item first):\n"
            "Tritanium\t10000\n"
            "Pyerite\t5000\n\n"
            "Tab-separated (qty first):\n"
            "10000\tTritanium\n"
            "5000\tPyerite"
        ),
        "pricer.input_label": "Paste EFT fitting or item list:",
        "pricer.price_items": "Price Items",
        "pricer.fetching_prices": "Fetching prices...",
        "pricer.format_label": "Format",
        "pricer.format_multibuy": "Multibuy/Item List",
        "pricer.totals": "Totals",
        "pricer.column_icon": "Icon",
        "pricer.column_icon_help": "Item icon.",
        "pricer.column_type_id_help": "Type ID.",
        "pricer.column_item_help": "Item name.",
        "pricer.column_qty": "Qty",
        "pricer.column_qty_help": "Quantity.",
        "pricer.column_slot": "Slot",
        "pricer.column_slot_help": "Slot type.",
        "pricer.column_local_sell": "{market_name} Sell",
        "pricer.column_local_sell_help": "{market_name} minimum sell price per unit.",
        "pricer.column_local_sell_volume": "{market_name} Vol",
        "pricer.column_local_sell_volume_help": "{market_name} sell volume.",
        "pricer.column_jita_sell": "Jita Sell",
        "pricer.column_jita_sell_help": "Jita sell price per unit.",
        "pricer.column_jita_buy": "Jita Buy",
        "pricer.column_jita_buy_help": "Jita buy price per unit.",
        "pricer.column_jita_sell_total": "Jita Sell Total",
        "pricer.column_jita_sell_total_help": "Total Jita sell value.",
        "pricer.column_jita_buy_total": "Jita Buy Total",
        "pricer.column_jita_buy_total_help": "Total Jita buy value.",
        "pricer.column_local_buy": "{market_name} Buy",
        "pricer.column_local_buy_help": "{market_name} maximum buy price per unit.",
        "pricer.column_local_sell_total": "{market_name} Sell Total",
        "pricer.column_local_sell_total_help": "Total {market_name} sell value.",
        "pricer.column_local_buy_total": "{market_name} Buy Total",
        "pricer.column_local_buy_total_help": "Total {market_name} buy value.",
        "pricer.column_volume": "Vol (m3)",
        "pricer.column_volume_help": "Volume per unit in m3.",
        "pricer.column_total_volume": "Total Vol (m3)",
        "pricer.column_total_volume_help": "Total volume (Qty x Volume).",
        "pricer.column_category_help": "Item category.",
        "pricer.column_avg_daily_volume": "Avg/Day",
        "pricer.column_avg_daily_volume_help": "Average daily sales volume (30-day).",
        "pricer.column_days_of_stock": "Days Stock",
        "pricer.column_days_of_stock_help": "Days of stock remaining based on average sales.",
        "pricer.column_is_doctrine_help": "Item is used in doctrine fits.",
        "pricer.column_doctrine_ships_help": "Doctrine ships that use this item.",
        "pricer.metric_local_sell_help": "Total value at {market_name} sell prices.",
        "pricer.metric_local_buy_help": "Total value at {market_name} buy prices.",
        "pricer.metric_jita_sell_help": "Total value at Jita sell prices.",
        "pricer.metric_jita_buy_help": "Total value at Jita buy prices.",
        "pricer.total_volume_label": "Total Volume",
        "pricer.items": "Items",
        "pricer.display": "Display",
        "pricer.display_item_prices": "item prices",
        "pricer.display_total_prices": "total prices",
        "pricer.display_help": "Toggle between per-unit prices and totals.",
        "pricer.show_jita_prices": "Show Jita Prices",
        "pricer.show_stock_metrics": "Show Stock Metrics",
        "pricer.show_stock_metrics_help": "Show average daily volume and days of stock.",
        "pricer.highlight_doctrine_items": "Highlight Doctrine Items",
        "pricer.highlight_doctrine_items_help": "Highlight items used in doctrine fits.",
        "pricer.show_targets": "Show Doctrine Targets",
        "pricer.show_targets_help": "Show each item's doctrine target and local stock as a percent of that target.",
        "pricer.column_target": "Target",
        "pricer.column_target_help": "Doctrine target for this item: MAX(quantity per fit × fit target) across the fits that use it. Blank if no doctrine fit on this market uses the item.",
        "pricer.column_pct_of_target": "% of Target",
        "pricer.column_pct_of_target_help": "Local stock as a percent of the doctrine target.",
        "pricer.filter.label": "Filters",
        "pricer.filter.below_target": "Below target",
        "pricer.filter.above_jita": "Above {pct}% of Jita price",
        "pricer.filter.no_matches": "No items match the selected filters.",
        "pricer.targets_unavailable": "Doctrine targets could not be loaded. The target columns and the Below target filter are hidden.",
        "pricer.issues": "Issues",
        "pricer.unpriced_items": "⚠️ {count} items could not be priced",
        # Janice-style appraisal card layout
        "pricer.appraisal.title": "Appraisal - {fit_name} @ {market_name}",
        "pricer.appraisal.title_empty": "New appraisal — paste an EFT fit or item list",
        "pricer.appraisal.label_created": "Created",
        "pricer.appraisal.label_priced_at": "Priced at",
        "pricer.appraisal.label_volume": "Volume",
        "pricer.appraisal.label_buy": "Buy",
        "pricer.appraisal.label_split": "Split",
        "pricer.appraisal.label_sell": "Sell",
        "pricer.appraisal.fit_name_default": "Multibuy",
        "pricer.appraisal.action_download": "📥 Download CSV",
        "pricer.appraisal.action_reset": "🔄 Reset",
        # Fit Availability
        "pricer.fits.section_header": "Fit Availability",
        "pricer.fits.headline_unit": "fits available",
        "pricer.fits.headline_zero_label": "No fits available from current stock",
        "pricer.fits.metric_items_in_fit": "Items in fit",
        "pricer.fits.metric_bottleneck": "Bottleneck items",
        "pricer.fits.metric_total_isk": "Total cost @ local sell",
        "pricer.fits.toggle_equivalents": "Use faction equivalents",
        "pricer.fits.toggle_equivalents_help": (
            "Aggregate stock across faction-equivalent modules (e.g. all Heavy Pulse Laser II variants)."
        ),
        "pricer.fits.equivalents_unavailable": (
            "Equivalents lookup unavailable; using raw stock."
        ),
        "pricer.fits.bottleneck_caption": (
            "Bottleneck: {name} — have {stock}, need {required} per fit."
        ),
        "pricer.fits.callout_zero": "No fits available. Constraining items:",
        "pricer.fits.callout_low": "Only {count} fits available. Constraining items:",
        "pricer.fits.callout_more": "+{count} more",
        "pricer.fits.column_required": "Per Fit",
        "pricer.fits.column_in_stock": "In Stock",
        "pricer.fits.column_fits_possible": "Fits",
        "pricer.fits.column_status": "Status",
        "pricer.fits.column_equivalents": "🔄",
        "pricer.fits.column_equivalents_help": "Stock includes faction-equivalent modules.",
        "pricer.fits.total_isk_partial": "(partial: {count} item unpriced)",
        "pricer.fits.total_isk_partial_plural": "(partial: {count} items unpriced)",
        "pricer.fits.stock_unknown_warning": (
            "{count} item has unknown stock (no local market data); fits-available may be understated."
        ),
        "pricer.fits.stock_unknown_warning_plural": (
            "{count} items have unknown stock (no local market data); fits-available may be understated."
        ),
        "pricer.jita_provider_failed": (
            "Jita prices unavailable for {count} item(s); their Jita columns show 0."
        ),
        "pricer.error_processing": (
            "Pricing failed. Check input formatting and try again; "
            "details are in the application log."
        ),
        "build_costs.title": "Build Cost Tool",
        "build_costs.category_label": "Select a category",
        "build_costs.category_placeholder": "Ship",
        "build_costs.category_help": "Select a category to filter the groups and items by.",
        "build_costs.group_label": "Select a group",
        "build_costs.item_label": "Select an item",
        "build_costs.runs_label": "Runs",
        "build_costs.me_label": "ME",
        "build_costs.te_label": "TE",
        "build_costs.material_price_source_label": "Select a material price source",
        "build_costs.material_price_source_help": (
            "This is the source of the material prices used in the calculations. ESI Average "
            "is the CCP average price used in the in-game industry window, Jita Sell is the "
            "minimum sale price in Jita, and Jita Buy is the maximum buy price in Jita."
        ),
        "build_costs.price_source_esi_average": "ESI Average",
        "build_costs.price_source_jita_sell": "Jita Sell",
        "build_costs.price_source_jita_buy": "Jita Buy",
        "build_costs.show_closed_structures_label": "Show closed structures",
        "build_costs.show_closed_structures_help": "Show structures not open to the public.",
        "build_costs.recalculate_for_structure": "Recalculate to see costs for {structure}.",
        "build_costs.structure_compare_label": "Structures",
        "build_costs.structure_compare_placeholder": "All Structures",
        "build_costs.structure_compare_help": (
            "Select a structure to compare the build cost against. Leave empty to show all "
            "structures."
        ),
        "build_costs.parameters_changed": (
            "⚠️ Parameters have changed. Click 'Recalculate' to get updated results."
        ),
        "build_costs.calculate": "Calculate",
        "build_costs.recalculate": "Recalculate",
        "build_costs.calculate_help": "Click to calculate the cost for the selected item.",
        "build_costs.industry_indexes_last_updated": "Industry indexes last updated: {timestamp}",
        "build_costs.progress_start": "Fetching data from {total} structures...",
        "build_costs.progress_fetching": "Fetching {current} of {total} structures: {structure}",
        "build_costs.no_results": (
            "No results returned. This is likely due to problems with the external industry data "
            "API. Please try again later."
        ),
        "build_costs.header": "Build cost for {item_name}",
        "build_costs.summary": (
            "Build cost for {item_name} with {runs} runs, {me} ME, {te} TE, {price_source} "
            "material price (type_id: {type_id})"
        ),
        "build_costs.metric_build_cost_per_unit": "Build cost per unit",
        "build_costs.metric_build_cost_per_unit_help": (
            "Based on the lowest cost structure: {structure}"
        ),
        "build_costs.metric_total_build_cost": "Total Build Cost",
        "build_costs.materials_job_cost": (
            "**Materials:** {materials} ISK | **Job cost:** {job_cost} ISK"
        ),
        "build_costs.market_price_summary": (
            "**{market_name} price:** <span style='color: orange;'>{price} ISK</span> "
            "(profit: {profit} ISK | {margin}%)"
        ),
        "build_costs.no_market_price": "No {market_name} price data found for this item",
        "build_costs.jita_price_summary": (
            "**Jita price:** <span style='color: orange;'>{price} ISK</span> "
            "(profit: {profit} ISK | {margin}%)"
        ),
        "build_costs.no_jita_price": "No Jita price data found for this item",
        "build_costs.super_note": (
            '<span style="font-weight: bold;">Note:</span> '
            '<span style="color: orange;">Only structures configured for supercapital '
            "construction are displayed.</span>"
        ),
        "build_costs.material_breakdown": "Material Breakdown",
        "build_costs.material_breakdown_for_structure": "Material Breakdown: {structure}",
        "build_costs.material_breakdown_selector": "Select a structure to view material breakdown",
        "build_costs.material_breakdown_selector_help": (
            "Choose a structure to see detailed material costs and quantities."
        ),
        "build_costs.material_breakdown_missing": "No data found for structure: {structure}",
        "build_costs.material_breakdown_summary": (
            "{item} Material Cost: <span style='color: orange;'>**{cost} ISK**</span> "
            "(*{volume} m3*) - {price_source}"
        ),
        "build_costs.material_breakdown_tip": (
            "💡 **Tip:** You can download this data as CSV using the download icon (⬇️) "
            "in the top-right corner of the table above."
        ),
        "build_costs.selected_structure": "Selected structure",
        "build_costs.empty_subheader": "WC Markets Build Cost Tool",
        "build_costs.empty_description": (
            "Find a build cost for an item by selecting a category, group, and item in the "
            "sidebar. The build cost is calculated for all structures in the database and "
            "ordered by total cost from lowest to highest. You can also compare against a "
            "specific structure and inspect a material breakdown for each result."
        ),
        "build_costs.tool_description": """
    - <span style="font-weight: bold; color: orange;">Runs:</span> The number of runs to calculate the cost for.
    - <span style="font-weight: bold; color: orange;">ME:</span> The material efficiency of the blueprint. (default 0)
    - <span style="font-weight: bold; color: orange;">TE:</span> The time efficiency of the blueprint. (default 0)
    - <span style="font-weight: bold; color: orange;">Material price source:</span> The source of the material prices used in the calculations.
        - *ESI Average* - the CCP average price used in the in-game industry window.
        - *Jita Sell* - the minimum price of sale orders in Jita.
        - *Jita Buy* - the maximum price of buy orders in Jita.
    - <span style="font-weight: bold; color: orange;">Structure:</span> The structure to compare the cost to build against. (optional)
    - <span style="font-weight: bold; color: orange;">Skills:</span> All skills are assumed to be at level 5.
    """,
        "build_costs.no_buildable_items": (
            "No buildable items found for group: {group_name}. This may indicate a missing SDE "
            "table such as `industryActivityProducts`. Try syncing the database or selecting a "
            "different group."
        ),
        "build_costs.load_items_error": "Failed to load items for group: {error}",
        "build_costs.invalid_selected_item": "Selected item: {item_name} is not a buildable item",
        "build_costs.item_not_found": "Selected item: {item_name} was not found in the types database",
        "build_costs.invalid_item": "Invalid item: {error}",
        "build_costs.select_valid_item": (
            "Selected item: {item_name} is not a buildable item. Please select a valid item "
            "from the sidebar."
        ),
        "build_costs.unknown_type": "Unknown ({type_id})",
        "build_costs.special_group_sovereignty_hub": "Sovereignty Hub",
        "build_costs.column_structure": "Structure",
        "build_costs.column_structure_help": "Structure name.",
        "build_costs.column_structure_type": "Type",
        "build_costs.column_units": "Units",
        "build_costs.column_units_help": "Number of units built.",
        "build_costs.column_total_cost": "Total Cost",
        "build_costs.column_total_cost_help": "Total cost of building the units.",
        "build_costs.column_cost_per_unit": "Cost per Unit",
        "build_costs.column_cost_per_unit_help": "Cost per unit of the item.",
        "build_costs.column_material_cost": "Material Cost",
        "build_costs.column_material_cost_help": "Total material cost.",
        "build_costs.column_total_job_cost": "Total Job Cost",
        "build_costs.column_total_job_cost_help": (
            "Total job cost including facility tax, SCC surcharge, and system cost index."
        ),
        "build_costs.column_facility_tax": "Facility Tax",
        "build_costs.column_facility_tax_help": "Facility tax cost.",
        "build_costs.column_scc_surcharge": "SCC Surcharge",
        "build_costs.column_scc_surcharge_help": "SCC surcharge cost.",
        "build_costs.column_system_cost_index": "Cost Index",
        "build_costs.column_rigs": "Rigs",
        "build_costs.column_rigs_help": "Rigs fitted to the structure.",
        "build_costs.column_comparison_cost": "Comparison Cost",
        "build_costs.column_comparison_cost_help": "Difference from the selected structure total cost.",
        "build_costs.column_comparison_cost_per_unit": "Comparison Cost per Unit",
        "build_costs.column_comparison_cost_per_unit_help": (
            "Difference from the selected structure cost per unit."
        ),
        "build_costs.column_material_help": "The name of the required material.",
        "build_costs.column_quantity": "Quantity",
        "build_costs.column_quantity_help": "Amount of material needed.",
        "build_costs.column_volume_per_unit": "Volume/Unit",
        "build_costs.column_volume_per_unit_help": "Volume per unit of material (m3).",
        "build_costs.column_total_volume": "Total Volume",
        "build_costs.column_total_volume_help": "Total volume of this material (m3).",
        "build_costs.column_unit_price": "Unit Price",
        "build_costs.column_unit_price_help": "Cost per unit of material (ISK).",
        "build_costs.column_total_cost_materials_help": "Total cost for this material (ISK).",
        "build_costs.column_percent_total": "% of Total",
        "build_costs.column_percent_total_help": "Percentage of the total material cost.",
        "build_costs.data_source_description": (
            "Stored builder costs are loaded directly from the market database. "
            "Use the sidebar to filter the cached rows by category, group, and item."
        ),
        "build_costs.quantity_label": "Quantity",
        "build_costs.quantity_help": "Multiplier applied to the stored per-unit build cost.",
        "build_costs.no_cost_data": (
            "No stored builder-cost rows were found in this market database. Run the backend "
            "builder-cost collection job and sync the market DB, then reload this page."
        ),
        "build_costs.no_cost_data_for_item": (
            "No stored builder-cost row was found for type_id {type_id}."
        ),
        "build_costs.db_summary": (
            "Stored build data for {item_name}. Quantity: {quantity}, cached ME: {me}, "
            "cached runs: {runs}, type_id: {type_id}."
        ),
        "build_costs.metric_build_time_per_unit": "Build time per unit",
        "build_costs.metric_total_build_time": "Total build time",
        "build_costs.cost_updated": "Stored builder cost last updated: {fetched_at}",
        "build_costs.detail_header": "Stored Build Cost",
        "build_costs.group_catalog_header": "Stored build costs in {group_name}",
        "build_costs.not_available": "N/A",
        "build_costs.column_build_time_per_unit": "Build Time / Unit",
        "build_costs.column_total_build_time": "Total Build Time",
        "build_costs.column_cached_me": "Cached ME",
        "build_costs.column_cached_runs": "Cached Runs",
        "build_costs.column_fetched_at": "Fetched At",
        "hit_list.title": "{market_name} Doctrine Hit List",
        "hit_list.description": (
            "What the market is missing to reach doctrine targets and to cover the "
            "coming days of sales. Narrow it to a doctrine or fit, then copy the restock list."
        ),
        "hit_list.no_fits": (
            "No doctrine fits could be loaded for this market. "
            "If the market has doctrines, try refreshing."
        ),
        "hit_list.error_loading_data": (
            "Local stock could not be read, so the hit list is not shown. Try refreshing."
        ),
        "hit_list.sales_unavailable": (
            "30-day sales history is unavailable. Selected quantities use doctrine targets only."
        ),
        "hit_list.filter_doctrine": "Doctrine",
        "hit_list.filter_doctrine_all": "All doctrines",
        "hit_list.filter_fit": "Fit",
        "hit_list.filter_fit_all": "All fits",
        "hit_list.filter_items": "Doctrine items",
        "hit_list.filter_items_all": "All items in scope",
        "hit_list.filter_search": "Search items",
        "hit_list.filter_search_placeholder": "Item name",
        "hit_list.filter_coverage_days": "Days of cover",
        "hit_list.filter_coverage_days_help": (
            "How many days of sales the stock should last. Sizes the days-of-cover need."
        ),
        "hit_list.filter_show": "Show",
        "hit_list.show_needs": "Needs restock",
        "hit_list.show_target": "Below target",
        "hit_list.show_coverage": "Under {days} days",
        "hit_list.show_all": "All items",
        "hit_list.filter_source": "Source",
        "hit_list.filter_source_help": (
            "Buildable: items with a manufacturing blueprint. "
            "Faction/Meta: items that cannot be built, such as faction, deadspace, "
            "and named meta items."
        ),
        "hit_list.source_all": "All",
        "hit_list.source_buildable": "Buildable",
        "hit_list.source_faction_meta": "Faction/Meta",
        "hit_list.buildable_unavailable": (
            "Buildable flags are unavailable, so the Buildable / Faction/Meta "
            "filter is hidden."
        ),
        "hit_list.filter_urgency": "Urgency",
        "hit_list.critical": "Critical",
        "hit_list.needs_attention": "Needs attention",
        "hit_list.filter_categories": "Categories",
        "hit_list.metric_items": "Doctrine items",
        "hit_list.metric_items_help": (
            "Items matching the filters before Show narrows the table."
        ),
        "hit_list.metric_below_target": "Below target",
        "hit_list.metric_below_target_help": "Items with less stock than their doctrine target.",
        "hit_list.metric_under_coverage": "Under {days} days of cover",
        "hit_list.metric_under_coverage_help": (
            "Items whose stock lasts fewer than {days} days at the 30-day average daily sales."
        ),
        "hit_list.metric_out_of_stock": "Out of stock",
        "hit_list.metric_out_of_stock_help": "Items with no units on local sell orders.",
        "hit_list.table_caption": "{show} · Showing {shown} of {total} matching items",
        "hit_list.selected_count": " · {count} selected for the restock list",
        "hit_list.clear_filters": "Clear item filters",
        "hit_list.column_fit_counts": "Fits available / target",
        "hit_list.column_fit_counts_help": (
            "Complete fits the market can supply across all required items, even hidden ones, "
            "and the fit target. Select a shared item to see each fit separately below."
        ),
        "hit_list.column_selected": "Selected",
        "hit_list.column_selected_help": (
            "Units to build or buy based on the Quantity setting. "
            "Multibuy and CSV skip blanks. Select rows to limit both exports."
        ),
        "hit_list.empty_view": "No items match these filters.",
        "hit_list.column_target_pct": "% of target",
        "hit_list.column_target_pct_help": "Stock as a percent of the target.",
        "hit_list.column_stock": "Stock",
        "hit_list.column_stock_help": (
            "Units on local sell orders. Includes equivalent modules where the "
            "market treats them as interchangeable."
        ),
        "hit_list.column_target": "Target",
        "hit_list.column_target_help": (
            "Largest (qty per fit × fit target) among the fits in view that use the item."
        ),
        "hit_list.column_need_target": "To target",
        "hit_list.column_need_target_help": (
            "Units missing to reach the target. Blank when stock meets it."
        ),
        "hit_list.column_days": "Days left",
        "hit_list.column_days_help": (
            "Stock ÷ 30-day average daily sales. "
            "Blank when the item had no sales in the last 30 days."
        ),
        "hit_list.column_need_coverage": "{days}-day cover",
        "hit_list.column_need_coverage_help": (
            "Units missing to hold {days} days of sales at the 30-day average. "
            "Blank when stock covers it."
        ),
        "hit_list.column_ships": "Used in",
        "hit_list.column_ships_help": (
            "Ships whose doctrine fits use the item, largest requirement first."
        ),
        "hit_list.shopping_header": "Restock list",
        "hit_list.shopping_basis": "Quantity",
        "hit_list.shopping_basis_help": (
            "Sets the Selected column. Larger of both covers the target and the days of cover."
        ),
        "hit_list.basis_max": "Larger of both",
        "hit_list.basis_target": "To target",
        "hit_list.basis_coverage": "{days}-day cover",
        "hit_list.shopping_scope_selected": "Items to restock from selected rows: {count}.",
        "hit_list.shopping_scope_all": "Items to restock: {count}.",
        "hit_list.shopping_empty": "Nothing to restock for these rows.",
        "hit_list.shopping_hint": "Paste into EVE Multibuy or a JEveAssets Stockpile.",
        "hit_list.breakdown_header": "Fit breakdown",
        "hit_list.breakdown_hint": "Select rows in the table to see every fit that uses them.",
        "hit_list.column_ship": "Ship",
        "hit_list.column_fit": "Fit",
        "hit_list.column_doctrines": "Doctrines",
        "hit_list.column_fit_qty": "Qty per fit",
        "hit_list.column_fit_qty_help": "Units of the item in one fit.",
        "hit_list.column_fits_supplied": "Fits this item supplies",
        "hit_list.column_fits_supplied_help": (
            "How many of this fit the item's stock can supply (stock ÷ qty per fit)."
        ),
        "hit_list.column_cover_pct": "Of fit target",
        "hit_list.column_cover_pct_help": (
            "Fits this item supplies as a percent of the fit target, capped at 100%."
        ),
    },
    "zh": {
        "pricer.stock.status": "库存状态",
        "pricer.stock.critical": "严重不足",
        "pricer.stock.understocked": "库存不足",
        "pricer.stock.healthy": "健康",
        "app.page_title": "凛冬联盟市场",
        "app.language_label": "语言",
        "nav.section.market_stats": "市场统计",
        "nav.section.analysis_tools": "分析工具",
        "nav.section.data": "数据",
        "nav.page.market_stats": "📈市场统计",
        "nav.page.low_stock": "⚠️低库存",
        "nav.page.import_helper": "📦进货助手",
        "nav.page.builder_helper": "🔨制造助手",
        "nav.page.doctrine_status": "⚔️建制状态",
        "nav.page.doctrine_report": "📝建制报告",
        "nav.page.build_costs": "🏗️制造成本",
        "nav.page.pricer": "🏷️估价器",
        "nav.page.downloads": "📥下载",
        "nav.page.market_dashboard": "📊 仪表盘",
        "dashboard.title": "{market_name} 市场仪表盘",
        "dashboard.market_overview": "市场概览",
        "dashboard.commodity_tables": "商品表格",
        "dashboard.market_activity": "市场活动",
        "dashboard.kpi_total_market_value": "市场总值",
        "dashboard.kpi_active_sell_orders": "卖单数量",
        "dashboard.kpi_active_buy_orders": "买单数量",
        "dashboard.kpi_items_listed": "上架物品",
        "dashboard.kpi_last_updated": "最近更新",
        "dashboard.doctrine_ships": "建制舰船 \u2014 库存与目标",
        "dashboard.popular_modules": "热门装备 \u2014 需求与价格",
        "dashboard.column_target": "目标",
        "dashboard.column_ship_hulls": "舰体",
        "dashboard.column_fits_available": "可用装配",
        "dashboard.column_status": "状态",
        "dashboard.column_target_pct": "装配目标 %",
        "dashboard.column_qty_needed": "需求数量",
        "dashboard.column_fits": "装配数",
        "dashboard.doctrine_modules": "建制装备 \u2014 库存与目标",
        "dashboard.filter_label": "筛选",
        "dashboard.filter_low_stock": "低库存",
        "dashboard.filter_all": "全部",
        "dashboard.filter_showing": "显示:",
        "dashboard.shortcut_key": "行内按钮：*{market_icon}* 打开 {market_stats} · *{doctrine_icon}* 打开 {doctrine_status}",
        "doctrine_status.module_filter_banner": "正在显示使用 **{module_name}** 的装配（{fit_count} 项）",
        "nav.back_to_dashboard": "← 仪表盘",
        "doctrine_status.ship_filter_banner": "正在显示 **{ship_name}**（{fit_count} 项装配）",
        "doctrine_status.show_all_fits": "✕ 显示全部装配",
        "doctrine_status.module_filter_unavailable": "找不到模块 ID {module_id} 的装配信息，无法应用模块筛选。",
        "doctrine_status.title": "{market_name} 建制状态",
        "doctrine_status.tab_market_stock": "市场库存",
        "doctrine_status.tab_fit_details": "装配详情",
        "doctrine_status.show_fit_details": "显示装配详情",
        "doctrine_status.low_stock_modules": "低库存装备",
        "doctrine_status.no_fits": "数据库中未找到舰队配置。",
        "doctrine_report.subtitle": "{market_name} 舰队配置市场状态",
        "doctrine_report.no_data": "没有可显示的数据",
        "doctrine_report.metric_total_fits": "可用总配置数",
        "doctrine_report.metric_total_hulls": "船体总数",
        "doctrine_report.metric_avg_target_pct": "平均目标百分比",
        "doctrine_report.role_dps": "💥 **DPS** - 主力输出舰船",
        "doctrine_report.role_logi": "🏥 **后勤** - 维修后勤舰船",
        "doctrine_report.role_links": "📡 **指挥** - 指挥舰船",
        "doctrine_report.role_support": "🛠️ **支援** - EWAR、截击及其他支援舰船",
        "doctrine_report.stock_status": "库存状态",
        "doctrine_report.stock_status_summary": (
            "*显示所选配置中每艘船最低库存的三个模块的库存状态摘要。括号内的数字表示当前库存可支持的配置数量。"
            "使用复选框选择要导出的物品。*"
        ),
        "doctrine_report.fit_id": "建制 ID",
        "doctrine_report.target": "目标",
        "doctrine_report.no_target_found": "未找到该配置的目标值",
        "doctrine_report.equivalent_stock_caption": "🔄 库存包含等效模块",
        "doctrine_report.no_fits": "数据库中未找到舰队配置。",
        "doctrine_report.select_doctrine": "选择建制",
        "doctrine_report.target_multiplier": "目标倍率",
        "doctrine_report.target_multiplier_help": "该倍率会应用到每个建制的目标值上，用于让目标更激进或更保守。默认值为 1.0。",
        "doctrine_report.current_target_multiplier": "当前目标倍率: {value}",
        "doctrine_report.ship_image_not_available": "🚀 舰船图像不可用",
        "doctrine_report.doctrine_id": "建制 ID: {doctrine_id}",
        "doctrine_report.selected_items": "已选物品",
        "doctrine_report.modules_label": "模块:",
        "doctrine_report.no_items_selected": "未选择任何物品",
        "doctrine_report.export_options": "导出选项",
        "doctrine_report.download_csv": "📥 下载 CSV",
        "doctrine_report.clear_selection": "🗑️ 清除选择",
        "doctrine_report.column_target_pct": "目标 %",
        "doctrine_report.column_target": "目标",
        "doctrine_report.column_target_help": "库存需要达到的配置数量。",
        "doctrine_report.column_daily_sales": "日均销量",
        "doctrine_report.column_daily_sales_help": "过去 30 天的平均日销量。",
        "doctrine_report.column_group_help": "舰船分组。",
        "doctrine_report.column_ship": "舰船",
        "doctrine_report.column_ship_help": "舰船名称。",
        "doctrine_report.column_ship_id_help": "舰船类型 ID。",
        "doctrine_report.column_fit_id": "配置 ID",
        "doctrine_report.column_fit_id_help": "舰队配置 ID。",
        "doctrine_report.column_price_help": "舰船价格。",
        "doctrine_report.column_total_cost": "总成本",
        "doctrine_report.column_total_cost_help": "该建制的总成本。",
        "common.market_hub": "市场中心",
        "common.select": "选择",
        "common.item": "物品",
        "common.category": "类别",
        "common.group": "分组",
        "common.price": "价格",
        "low_stock.title": "{market_name} 低库存工具",
        "low_stock.description": (
            "此页面显示市场中库存偏低的物品。**剩余天数** 列表示按历史平均销量计算，当前库存还能维持多少天。"
            "**已用于配置** 列显示使用该物品的舰船配置，以及当前库存可支持的配置数量。"
        ),
        "low_stock.filters_header": "筛选",
        "low_stock.filters_help": "使用以下筛选条件自定义低库存视图。",
        "low_stock.item_type_filters": "物品类型筛选",
        "low_stock.doctrine_only": "仅显示建制装备",
        "low_stock.doctrine_only_help": "仅显示建制装备。",
        "low_stock.tech2_only": "仅显示 Tech II",
        "low_stock.tech2_only_help": "仅显示 Tech II 物品（metaGroupID=2）。",
        "low_stock.faction_only": "仅显示势力物品",
        "low_stock.faction_only_help": "仅显示势力物品（metaGroupID=4）。",
        "low_stock.category_filter": "类别筛选",
        "low_stock.select_categories": "选择类别",
        "low_stock.select_categories_help": "选择一个或多个类别进行筛选。",
        "low_stock.doctrine_fit_filter": "建制筛选",
        "low_stock.select_doctrine": "选择建制",
        "low_stock.select_doctrine_help": "只显示建制装备。",
        "low_stock.select_fit": "选择建制",
        "low_stock.select_fit_help": "只显示建制装备。",
        "low_stock.days_filter": "剩余天数筛选",
        "low_stock.max_days_remaining": "最大剩余天数",
        "low_stock.max_days_remaining_help": "仅显示剩余天数小于或等于该值的物品。",
        "low_stock.show_zero_volume_items": "显示 0 销量物品",
        "low_stock.show_zero_volume_items_help": "包含过去 30 天平均销量为 0 的物品。",
        "low_stock.metric_critical": "严重短缺（≤3 天）",
        "low_stock.metric_low": "低库存（3-7 天）",
        "low_stock.metric_total": "筛选后总数",
        "low_stock.subheader_fit": "低库存: {ship_name}",
        "low_stock.subheader_doctrine": "低库存: {doctrine_name}",
        "low_stock.subheader_all": "低库存物品",
        "low_stock.column_select_help": "勾选要包含在 CSV 下载中的物品。",
        "low_stock.column_item_help": "物品名称。",
        "low_stock.column_volume_remaining": "剩余",
        "low_stock.column_volume_remaining_help": "当前市场中可用的总数量。",
        "low_stock.column_fits": "可配数量",
        "low_stock.column_fits_help": "按该物品库存可组装的总配置数。",
        "low_stock.column_days": "天数",
        "low_stock.column_days_help": "按历史平均销量估算的剩余天数。",
        "low_stock.column_avg_vol": "日销量",
        "low_stock.column_avg_vol_help": "过去 30 天平均日销量。",
        "low_stock.column_used_in_fits": "已用于配置",
        "low_stock.column_used_in_fits_help": "使用该物品的舰船配置。",
        "low_stock.column_category_help": "物品类别。",
        "low_stock.column_group_help": "物品分组。",
        "low_stock.export_header": "导出所选物品",
        "low_stock.reset_selections": "重置选择",
        "low_stock.reset_selections_help": "清除所有勾选的行以及下方的导出内容。",
        "low_stock.export_no_selection": "选择一行或多行以启用导出。",
        "low_stock.export_qty_caption": (
            "数量将每件物品补货至 {days} 天的库存（日均成交量 × {days} − 当前库存）。"
        ),
        "low_stock.chart_section": "按物品显示剩余天数",
        "low_stock.chart_title": "库存剩余天数",
        "low_stock.chart_days_label": "剩余天数",
        "low_stock.chart_critical_level": "严重阈值（3 天）",
        "builder_helper.title": "制造助手",
        "builder_helper.description": (
            "帮助你快速锁定适合给00市场供货的商品\n\n"
            "制造成本与市场价格分析，针对固定物品列表。"
            "制造成本来自本地同步的制造成本目录。"
            "ISK/小时 = （市场卖价 − 制造成本）÷ 制造时间 × 3600。"
        ),
        "import_helper.title": "{market_name} 进货助手",
        "import_helper.description": (
            "查找本地市场价格明显高于吉他卖价的物品。30 天利润使用 "
            "`(本地价格 - 吉他卖价) * 日均销量 * 30`，RRP 使用 `吉他卖价 * (1 + 加价率)`，"
            "资本利用率使用 `((本地价格 - 吉他卖价) - 运费) / 吉他卖价`。"
        ),
        "import_helper.caption_green": "绿色",
        "import_helper.caption_grey": "灰色",
        "import_helper.caption_estimated_price": (
            "{color_label}背景表示按吉他卖价140%估算的本地价格（无本地卖单）"
        ),
        "import_helper.caption_floored_volume": (
            "{color_label}背景表示 30 天成交量因历史不足而按0计算"
        ),
        "import_helper.filters_header": "筛选",
        "import_helper.categories": "类别",
        "import_helper.categories_help": "将表格限制为一个或多个物品类别。",
        "import_helper.search_items": "搜索物品",
        "import_helper.search_items_help": "不区分大小写的名称筛选。",
        "import_helper.profitable_only": "仅显示正利润",
        "import_helper.profitable_only_help": "隐藏本地市场价格不高于吉他卖价的物品。",
        "import_helper.min_capital_utilis": "最小资本利用率",
        "import_helper.min_capital_utilis_help": "0.10 表示运费后至少有 10% 的资本利用率。",
        "import_helper.min_turnover_30d": "最小 30 天成交额",
        "import_helper.min_turnover_30d_help": "隐藏 30 天成交额低于该值的物品。",
        "import_helper.shipping_cost_per_m3": "每立方米运费",
        "import_helper.shipping_cost_per_m3_help": "用于计算运费。默认值来自 settings.toml。",
        "import_helper.markup_margin": "加价率",
        "import_helper.markup_margin_help": "用于计算建议零售价。0.20 表示高于吉他卖价 20%。",
        "import_helper.metric_total_items": "物品总数",
        "import_helper.metric_profitable_items": "正利润物品",
        "import_helper.metric_avg_capital_utilis": "平均资本利用率",
        "import_helper.column_item_help": "如有可用翻译则显示本地化物品名称。",
        "import_helper.column_rrp_help": "基于吉他卖价和加价率计算的建议零售价。",
        "import_helper.column_jita_sell_help": "吉他卖单价格。",
        "import_helper.column_jita_buy_help": "吉他买单价格。",
        "import_helper.column_shipping_help": "按物品体积 m3 乘以 {shipping_cost_per_m3} 计算。",
        "import_helper.column_profit_30d_help": "按（本地价格 - 吉他卖价）乘以日均销量再乘 30 计算。",
        "import_helper.column_turnover_30d_help": "30 天销量乘以 吉他卖价。",
        "import_helper.column_volume_30d_help": "日均销量乘以 30。",
        "import_helper.column_capital_utilis_help": "按 ((本地价格 - 吉他卖价) - 运费) / 吉他卖价 计算。",
        "import_helper.column_rrp": "建议价",
        "import_helper.column_jita_sell": "吉他卖价",
        "import_helper.column_jita_buy": "吉他买价",
        "import_helper.column_shipping": "运费",
        "import_helper.column_profit_30d": "30 天利润",
        "import_helper.column_turnover_30d": "30 天成交额",
        "import_helper.column_volume_30d": "30 天销量",
        "import_helper.column_capital_utilis": "资本利用率",
        "builder_helper.filters_header": "筛选",
        "builder_helper.categories": "类别",
        "builder_helper.categories_help": "将表格限制为一个或多个物品类别。",
        "builder_helper.search_items": "搜索物品",
        "builder_helper.search_items_help": "不区分大小写的名称筛选。",
        "builder_helper.loading": "正在加载制造助手数据…",
        "builder_helper.error_loading_data": "无法加载制造助手数据。检查本地数据库状态并尝试刷新。",
        "builder_helper.no_data": "没有可用的工业者数据。",
        "builder_helper.price_basis_label": "盈利基于",
        "builder_helper.price_basis_avg": "30 天均价",
        "builder_helper.price_basis_current": "当前价格",
        "builder_helper.metric_items": "物品",
        "builder_helper.metric_with_build_cost": "有制造成本",
        "builder_helper.metric_profitable": "有利润（vs 本地卖价）",
        "builder_helper.column_item_name": "物品名称",
        "builder_helper.column_item_name_help": "物品的类型名称。",
        "builder_helper.column_category": "类别",
        "builder_helper.column_category_help": "物品类别。",
        "builder_helper.column_group": "分组",
        "builder_helper.column_group_help": "物品分组。",
        "builder_helper.column_market_sell_price": "本地卖价",
        "builder_helper.column_market_sell_price_help": "本地市场的最低卖价 (4-HWWF)。如果没有本地卖单，则使用吉他卖价 × 1.4。",
        "builder_helper.column_jita_sell_price": "吉他卖价",
        "builder_helper.column_jita_sell_price_help": "吉他卖单价格 (Fuzzwork)。",
        "builder_helper.column_build_cost": "制造成本",
        "builder_helper.column_build_cost_help": "来自已同步制造成本目录的单位制造总成本 (ME10/TE10, Sotiyo, Null-sec)。",
        "builder_helper.column_cap_utils": "资本利用率",
        "builder_helper.column_cap_utils_help": "（本地卖价 − 制造成本）÷ 制造成本",
        "builder_helper.column_isk_per_hour": "ISK/小时",
        "builder_helper.column_isk_per_hour_help": "（本地卖价 − 制造成本）÷ 制造时间 × 3600。",
        "builder_helper.column_profit_30d": "30 天利润",
        "builder_helper.column_profit_30d_help": "（本地卖价 − 制造成本）× 30 天销量",
        "builder_helper.column_turnover_30d": "30 天成交额",
        "builder_helper.column_turnover_30d_help": "吉他卖价 × 30 天销量",
        "builder_helper.column_volume_30d": "30 天销量",
        "builder_helper.column_volume_30d_help": "过去 30 天的总成交量。",
        "builder_helper.footer": "制造成本来自已同步的制造成本目录 — Sotiyo / Null-sec / 系统成本奖金 −50% / 制造指数 3% / 无设施税。ME 与批次因等级而异（T1: ME10 / 10 批次；T2 模块/无人机/弹药: ME0–4 / 5–10 批次；T2 舰船: ME3 / 3 批次）。当没有本地卖单时，本地卖价回退至吉他价 × 1.4。",
        "doctrine_status.logo_not_found": "未找到徽标图片",
        "doctrine_status.downloads_hint": "完整数据导出请使用下载页面",
        "doctrine_status.filter_doctrine": "建制",
        "doctrine_status.filter_stock_status": "库存状态",
        "doctrine_status.filter_ship_group": "舰船分组",
        "doctrine_status.filter_module": "装备或弹药",
        "doctrine_status.no_filtered_fits": "所选筛选条件下未找到装配。",
        "doctrine_status.ship_group_help": "舰队建制分组。",
        "doctrine_status.image_not_available": "图片不可用",
        "doctrine_status.fit_id_label": "ID: {fit_id}",
        "doctrine_status.fit_name_label": "装配: {fit_name}",
        "doctrine_status.includes_equivalent_modules": "包含等效装备",
        "doctrine_status.critical_stock_level": "库存严重不足",
        "doctrine_status.low_stock_help": "库存偏低",
        "doctrine_status.view_stock_breakdown": "📋 查看库存明细",
        "doctrine_status.combined_stock_caption": "等效装备合并库存：",
        "doctrine_status.combined_total": "合计库存: {total}",
        "doctrine_status.fit_header": "{ship_name} - 装配 {fit_id}",
        "doctrine_status.load_fit_details": "加载装配详情",
        "doctrine_status.no_fit_details": "该装配没有可用的详细数据。",
        "doctrine_status.select_all": "📋 全选",
        "doctrine_status.clear_all": "🗑️ 全部清除",
        "doctrine_status.selected_items": "已选物品",
        "doctrine_status.selected_items_help": "点击复制图标将已选物品复制到剪贴板，格式为 Eve Multibuy/JEve Assets 库存清单。",
        "doctrine_status.render_market_data": "📊 生成导出市场数据",
        "doctrine_status.market_data": "市场数据",
        "doctrine_status.market_data_line": "  {name} (库存: {stock} | 装配数: {fits} | 需求: {need})",
        "doctrine_status.select_items_for_export": "勾选舰船和装备以加入导出列表。",
        "doctrine_status.column_qty_per_fit": "每套数量",
        "doctrine_status.column_qty_per_fit_help": "每套装配所需数量。",
        "doctrine_status.column_total_stock_help": "该物品的总库存。",
        "doctrine_status.column_category_id": "类别 ID",
        "doctrine_status.column_category_id_help": "物品类别 ID。",
        "market_stats.title": "Winter Coalition 市场统计 - {market_name} 市场 {header_env}",
        "market_stats.show_all_data": "显示全部数据",
        "market_stats.select_category": "选择类别",
        "market_stats.select_item": "选择物品",
        "market_stats.all_sell_orders": "全部卖单",
        "market_stats.winter_co_doctrine": "凛冬建制",
        "market_stats.category_plural": "{category_name}",
        "market_stats.thirty_day_market_stats": "30日市场统计（点击收起）",
        "market_stats.sell_orders_for": "{name} 的卖单",
        "market_stats.all_buy_orders": "全部买单",
        "market_stats.buy_orders_for": "{name} 的买单",
        "market_stats.market_value_buy_orders": "买单总价值",
        "market_stats.total_buy_orders": "买单总数",
        "market_stats.no_current_buy_orders": "{item_name} 当前没有买单",
        "market_stats.no_current_market_orders": "{item_name} 当前没有市场订单",
        "market_stats.market_history": "市场历史 - {item_name}",
        "market_stats.price_history": "价格历史 - {filter_info}",
        "market_stats.expand_market_history_data": "展开查看市场历史数据",
        "market_stats.fitting_data": "装配数据",
        "market_stats.update_data": "更新数据",
        "market_stats.next_update_countdown": "距离下次自动更新：{minutes} 分钟",
        "market_stats.no_new_data": "暂无新数据。",
        "sync_status.minutes_remaining": "距离下次更新还有 {minutes} 分钟",
        "sync_status.minute_remaining": "距离下次更新还有 1 分钟",
        "sync_status.awaiting_update": "等待下次更新…",
        "sync_status.countdown_unavailable": "更新时间不可用",
        "market_stats.downloads_hint": "*访问**下载**页面以导出市场、建制和 SDE 数据。*",
        "market_stats.date_range": "日期范围",
        "market_stats.available_data_range": "可用数据范围：{start} 到 {end}",
        "market_stats.days_shown": "显示天数",
        "market_stats.days_one_year": "1年",
        "market_stats.days_all": "全部",
        "market_stats.chart_controls": "图表控制",
        "market_stats.moving_average_period": "移动平均周期",
        "market_stats.moving_average": "移动平均",
        "market_stats.date_aggregation": "日期聚合",
        "market_stats.date_period": "日期周期",
        "market_stats.period_daily": "日",
        "market_stats.period_weekly": "周",
        "market_stats.period_monthly": "月",
        "market_stats.period_yearly": "年",
        "market_stats.date": "日期",
        "market_stats.date_help": "数据日期。",
        "market_stats.isk_volume": "ISK 交易额",
        "market_stats.isk_volume_help": "该时间段的 ISK 交易额。",
        "market_stats.filter_info_window": "范围: {window} | 周期: {date_period}",
        "market_stats.filter_info_category": " | 类别: {category_name}",
        "market_stats.no_market_history_for_category": "类别 {category_name} 没有市场历史数据",
        "market_stats.no_market_history": "没有可用的市场历史数据",
        "market_stats.no_market_history_selected_filters": "所选筛选条件下没有市场历史数据",
        "market_stats.thirty_day_market_stats_with_label": "30日市场统计（{label}）",
        "market_stats.insufficient_data": "该物品记录的数据不足",
        "market_stats.avg_daily_isk_30d": "30日平均日 ISK",
        "market_stats.this_week_delta": "本周 {value}%",
        "market_stats.avg_daily_items_30d": "30日平均日销量",
        "market_stats.total_value_30d": "30日总价值",
        "market_stats.total_volume_30d": "30日总销量",
        "market_stats.current_market_status": "当前市场状态",
        "market_stats.sell_price": "售价",
        "market_stats.delta_vs_jita": "相对吉他 {value}%",
        "market_stats.jita_sell_price": "吉他卖价",
        "market_stats.market_stock": "库存",
        "market_stats.pill_filter_label": "类别筛选",
        "market_stats.pill_all": "全部",
        "market_stats.pill_ships": "舰船",
        "market_stats.pill_doctrine_ships": "条令舰船",
        "market_stats.pill_modules": "装备",
        "market_stats.pill_materials": "材料",
        "market_stats.mineral_price_comparison": "基础矿物",
        "market_stats.isotope_and_fuel_block_comparison": "同位素与燃料块",
        "market_stats.sell_orders_value": "卖单总价值",
        "market_stats.total_sell_orders": "卖单量",
        "market_stats.fits_on_market": "市场可装配数",
        "market_stats.fit_target_delta": "装配: {fit_id}, 目标: {target}, 市场装配数: {fits_on_market}, 差值: {delta}",
        "market_stats.target_value": "目标: {target}",
        "market_stats.average_price": "平均价格",
        "market_stats.volume": "成交量",
        "market_stats.average_price_7d": "7日平均价格",
        "market_stats.average_volume_7d": "7日平均成交量",
        "market_stats.average_price_30d": "30日平均价格",
        "market_stats.average_volume_30d": "30日平均成交量",
        "market_stats.order_id": "订单 ID",
        "market_stats.duration": "时长",
        "market_stats.issued": "发布时间",
        "market_stats.expires": "到期时间",
        "pricer.title": "Winter Coalition 估价器",
        "pricer.description": "使用吉他和 {market_name} 市场数据为物品和装配定价。",
        "pricer.input_section": "输入",
        "pricer.input_placeholder": (
            "请粘贴以下任一格式：\n\n"
            "EFT 装配：\n"
            "[Hurricane, PVP Fit]\n"
            "Damage Control II\n"
            "1600mm Steel Plates II\n"
            "...\n\n"
            "制表符分隔（物品在前）：\n"
            "Tritanium\t10000\n"
            "Pyerite\t5000\n\n"
            "制表符分隔（数量在前）：\n"
            "10000\tTritanium\n"
            "5000\tPyerite"
        ),
        "pricer.input_label": "粘贴 EFT 装配或物品清单：",
        "pricer.price_items": "开始定价",
        "pricer.fetching_prices": "正在获取价格...",
        "pricer.format_label": "格式",
        "pricer.format_multibuy": "多买/物品清单",
        "pricer.totals": "汇总",
        "pricer.column_icon": "图标",
        "pricer.column_icon_help": "物品图标。",
        "pricer.column_type_id_help": "类型 ID。",
        "pricer.column_item_help": "物品名称。",
        "pricer.column_qty": "数量",
        "pricer.column_qty_help": "数量。",
        "pricer.column_slot": "槽位",
        "pricer.column_slot_help": "槽位类型。",
        "pricer.column_local_sell": "{market_name} 卖价",
        "pricer.column_local_sell_help": "{market_name} 每单位最低卖价。",
        "pricer.column_local_sell_volume": "{market_name} 挂单量",
        "pricer.column_local_sell_volume_help": "{market_name} 卖单数量。",
        "pricer.column_jita_sell": "吉他卖价",
        "pricer.column_jita_sell_help": "吉他每单位卖价。",
        "pricer.column_jita_buy": "吉他买价",
        "pricer.column_jita_buy_help": "吉他每单位买价。",
        "pricer.column_jita_sell_total": "吉他卖价总计",
        "pricer.column_jita_sell_total_help": "按吉他卖价计算的总价值。",
        "pricer.column_jita_buy_total": "吉他买价总计",
        "pricer.column_jita_buy_total_help": "按吉他买价计算的总价值。",
        "pricer.column_local_buy": "{market_name} 买价",
        "pricer.column_local_buy_help": "{market_name} 每单位最高买价。",
        "pricer.column_local_sell_total": "{market_name} 卖价总计",
        "pricer.column_local_sell_total_help": "按 {market_name} 卖价计算的总价值。",
        "pricer.column_local_buy_total": "{market_name} 买价总计",
        "pricer.column_local_buy_total_help": "按 {market_name} 买价计算的总价值。",
        "pricer.column_volume": "体积 (m3)",
        "pricer.column_volume_help": "每单位体积（m3）。",
        "pricer.column_total_volume": "总体积 (m3)",
        "pricer.column_total_volume_help": "总体积（数量 x 体积）。",
        "pricer.column_category_help": "物品类别。",
        "pricer.column_avg_daily_volume": "日均",
        "pricer.column_avg_daily_volume_help": "30日平均日成交量。",
        "pricer.column_days_of_stock": "库存天数",
        "pricer.column_days_of_stock_help": "基于日均销量估算的库存可维持天数。",
        "pricer.column_is_doctrine_help": "该物品用于建制装配。",
        "pricer.column_doctrine_ships_help": "使用该物品的建制舰船。",
        "pricer.metric_local_sell_help": "按 {market_name} 卖价计算的总价值。",
        "pricer.metric_local_buy_help": "按 {market_name} 买价计算的总价值。",
        "pricer.metric_jita_sell_help": "按吉他卖价计算的总价值。",
        "pricer.metric_jita_buy_help": "按吉他买价计算的总价值。",
        "pricer.total_volume_label": "总体积",
        "pricer.items": "物品",
        "pricer.display": "显示方式",
        "pricer.display_item_prices": "单价",
        "pricer.display_total_prices": "总价",
        "pricer.display_help": "在单价和总价之间切换。",
        "pricer.show_jita_prices": "显示吉他价格",
        "pricer.show_stock_metrics": "显示库存指标",
        "pricer.show_stock_metrics_help": "显示日均成交量和库存天数。",
        "pricer.highlight_doctrine_items": "高亮建制物品",
        "pricer.highlight_doctrine_items_help": "高亮用于建制装配的物品。",
        "pricer.show_targets": "显示建制目标",
        "pricer.show_targets_help": "显示每件物品的建制目标数量，以及本地库存占该目标的百分比。",
        "pricer.column_target": "目标",
        "pricer.column_target_help": "该物品的建制目标：在使用它的装配中取 MAX(每套装配数量 × 装配目标)。若本市场没有建制装配使用该物品则为空。",
        "pricer.column_pct_of_target": "目标完成率",
        "pricer.column_pct_of_target_help": "本地库存占建制目标的百分比。",
        "pricer.filter.label": "筛选",
        "pricer.filter.below_target": "低于目标",
        "pricer.filter.above_jita": "高于吉他价的 {pct}%",
        "pricer.filter.no_matches": "没有符合所选筛选条件的物品。",
        "pricer.targets_unavailable": "无法加载建制目标。目标列和“低于目标”筛选已隐藏。",
        "pricer.issues": "问题",
        "pricer.unpriced_items": "⚠️ 有 {count} 个物品无法定价",
        # Janice-style appraisal card layout
        "pricer.appraisal.title": "估价 - {fit_name} @ {market_name}",
        "pricer.appraisal.title_empty": "新建估价 — 粘贴 EFT 装配或物品清单",
        "pricer.appraisal.label_created": "创建时间",
        "pricer.appraisal.label_priced_at": "定价市场",
        "pricer.appraisal.label_volume": "体积",
        "pricer.appraisal.label_buy": "买入",
        "pricer.appraisal.label_split": "拆分",
        "pricer.appraisal.label_sell": "卖出",
        "pricer.appraisal.fit_name_default": "多买清单",
        "pricer.appraisal.action_download": "📥 下载 CSV",
        "pricer.appraisal.action_reset": "🔄 重置",
        # Fit Availability
        "pricer.fits.section_header": "装配可用性",
        "pricer.fits.headline_unit": "可装配数量",
        "pricer.fits.headline_zero_label": "当前库存无可用装配",
        "pricer.fits.metric_items_in_fit": "装配物品数",
        "pricer.fits.metric_bottleneck": "瓶颈物品数",
        "pricer.fits.metric_total_isk": "本地卖价总成本",
        "pricer.fits.toggle_equivalents": "使用派系等效物品",
        "pricer.fits.toggle_equivalents_help": (
            "汇总派系等效模块的库存（例如所有重型脉冲激光炮 II 变体）。"
        ),
        "pricer.fits.equivalents_unavailable": (
            "等效物品查询不可用；使用原始库存。"
        ),
        "pricer.fits.bottleneck_caption": (
            "瓶颈：{name} — 现有 {stock}，每套装配需要 {required}。"
        ),
        "pricer.fits.callout_zero": "无可用装配。受限物品：",
        "pricer.fits.callout_low": "仅有 {count} 套可用装配。受限物品：",
        "pricer.fits.callout_more": "另外 +{count} 项",
        "pricer.fits.column_required": "每套",
        "pricer.fits.column_in_stock": "库存",
        "pricer.fits.column_fits_possible": "可装配",
        "pricer.fits.column_status": "状态",
        "pricer.fits.column_equivalents": "🔄",
        "pricer.fits.column_equivalents_help": "库存包含派系等效模块。",
        "pricer.fits.total_isk_partial": "（部分：{count} 项未定价）",
        "pricer.fits.total_isk_partial_plural": "（部分：{count} 项未定价）",
        "pricer.fits.stock_unknown_warning": (
            "{count} 项物品库存未知（无本地市场数据）；可装配数量可能被低估。"
        ),
        "pricer.fits.stock_unknown_warning_plural": (
            "{count} 项物品库存未知（无本地市场数据）；可装配数量可能被低估。"
        ),
        "pricer.jita_provider_failed": (
            "{count} 项物品的吉他价格不可用；其吉他列显示为 0。"
        ),
        "pricer.error_processing": (
            "定价失败。请检查输入格式后重试；详细信息见应用日志。"
        ),
        "build_costs.title": "制造成本工具",
        "build_costs.category_label": "选择类别",
        "build_costs.category_placeholder": "舰船",
        "build_costs.category_help": "选择一个类别来筛选分组和物品。",
        "build_costs.group_label": "选择分组",
        "build_costs.item_label": "选择物品",
        "build_costs.runs_label": "制造次数",
        "build_costs.me_label": "ME",
        "build_costs.te_label": "TE",
        "build_costs.material_price_source_label": "选择材料价格来源",
        "build_costs.material_price_source_help": (
            "用于计算材料成本的价格来源。ESI Average 是游戏工业窗口使用的 CCP 平均价，"
            "Jita Sell 是吉他最低卖单价，Jita Buy 是吉他最高买单价。"
        ),
        "build_costs.price_source_esi_average": "ESI 平均价",
        "build_costs.price_source_jita_sell": "吉他卖价",
        "build_costs.price_source_jita_buy": "吉他买价",
        "build_costs.show_closed_structures_label": "显示非公开建筑",
        "build_costs.show_closed_structures_help": "显示不对公众开放的建筑。",
        "build_costs.recalculate_for_structure": "重新计算以查看 {structure} 的成本。",
        "build_costs.structure_compare_label": "建筑",
        "build_costs.structure_compare_placeholder": "所有建筑",
        "build_costs.structure_compare_help": "选择一个建筑来比较制造成本；留空则显示所有建筑。",
        "build_costs.parameters_changed": "⚠️ 参数已更改。请点击“重新计算”以刷新结果。",
        "build_costs.calculate": "计算",
        "build_costs.recalculate": "重新计算",
        "build_costs.calculate_help": "点击计算所选物品的制造成本。",
        "build_costs.industry_indexes_last_updated": "工业指数最后更新时间: {timestamp}",
        "build_costs.progress_start": "正在从 {total} 个建筑获取数据...",
        "build_costs.progress_fetching": "正在获取第 {current}/{total} 个建筑: {structure}",
        "build_costs.no_results": "没有返回结果。这通常意味着外部工业数据 API 出现问题，请稍后再试。",
        "build_costs.header": "{item_name} 的制造成本",
        "build_costs.summary": (
            "{item_name} 的制造成本计算参数: {runs} 次, ME {me}, TE {te}, "
            "材料价格来源为 {price_source} (type_id: {type_id})"
        ),
        "build_costs.metric_build_cost_per_unit": "单件制造成本",
        "build_costs.metric_build_cost_per_unit_help": "基于成本最低的建筑: {structure}",
        "build_costs.metric_total_build_cost": "总制造成本",
        "build_costs.materials_job_cost": "**材料:** {materials} ISK | **工单费:** {job_cost} ISK",
        "build_costs.market_price_summary": (
            "**{market_name} 价格:** <span style='color: orange;'>{price} ISK</span> "
            "(利润: {profit} ISK | {margin}%)"
        ),
        "build_costs.no_market_price": "未找到该物品在 {market_name} 的价格数据",
        "build_costs.jita_price_summary": (
            "**吉他价格:** <span style='color: orange;'>{price} ISK</span> "
            "(利润: {profit} ISK | {margin}%)"
        ),
        "build_costs.no_jita_price": "未找到该物品的吉他价格数据",
        "build_costs.super_note": (
            '<span style="font-weight: bold;">注意:</span> '
            '<span style="color: orange;">这里只显示可用于超级旗舰建造的建筑。</span>'
        ),
        "build_costs.material_breakdown": "材料明细",
        "build_costs.material_breakdown_for_structure": "材料明细: {structure}",
        "build_costs.material_breakdown_selector": "选择一个建筑查看材料明细",
        "build_costs.material_breakdown_selector_help": "选择一个建筑以查看详细材料数量和成本。",
        "build_costs.material_breakdown_missing": "未找到建筑数据: {structure}",
        "build_costs.material_breakdown_summary": (
            "{item} 材料成本: <span style='color: orange;'>**{cost} ISK**</span> "
            "(*{volume} m3*) - {price_source}"
        ),
        "build_costs.material_breakdown_tip": (
            "💡 **提示:** 你可以使用上方表格右上角的下载图标（⬇️）将数据导出为 CSV。"
        ),
        "build_costs.selected_structure": "选定建筑",
        "build_costs.empty_subheader": "WC Markets 制造成本工具",
        "build_costs.empty_description": (
            "在侧边栏选择类别、分组和物品即可查询制造成本。系统会计算数据库中所有建筑的造价，"
            "并按总成本从低到高排序。你也可以选择某个建筑进行对比，并查看每个结果的材料明细。"
        ),
        "build_costs.tool_description": """
    - <span style="font-weight: bold; color: orange;">制造次数:</span> 要计算的制造次数。
    - <span style="font-weight: bold; color: orange;">ME:</span> 蓝图材料效率。（默认 0）
    - <span style="font-weight: bold; color: orange;">TE:</span> 蓝图时间效率。（默认 0）
    - <span style="font-weight: bold; color: orange;">材料价格来源:</span> 计算中使用的材料价格来源。
        - *ESI 平均价* - 游戏工业窗口使用的 CCP 平均价。
        - *吉他卖价* - 吉他最低卖单价格。
        - *吉他买价* - 吉他最高买单价格。
    - <span style="font-weight: bold; color: orange;">建筑:</span> 用于比较制造成本的建筑。（可选）
    - <span style="font-weight: bold; color: orange;">技能:</span> 默认所有相关技能均为 5 级。
    """,
        "build_costs.no_buildable_items": (
            "分组 {group_name} 中没有可制造的物品。这可能表示缺少 SDE 表，例如 "
            "`industryActivityProducts`。请尝试同步数据库或选择其他分组。"
        ),
        "build_costs.load_items_error": "加载分组物品失败: {error}",
        "build_costs.invalid_selected_item": "所选物品 {item_name} 不是可制造物品",
        "build_costs.item_not_found": "在类型数据库中未找到所选物品: {item_name}",
        "build_costs.invalid_item": "无效物品: {error}",
        "build_costs.select_valid_item": "所选物品 {item_name} 不是可制造物品，请从侧边栏重新选择。",
        "build_costs.unknown_type": "未知 ({type_id})",
        "build_costs.special_group_sovereignty_hub": "主权中心",
        "build_costs.column_structure": "建筑",
        "build_costs.column_structure_help": "建筑名称。",
        "build_costs.column_structure_type": "类型",
        "build_costs.column_units": "数量",
        "build_costs.column_units_help": "制造出的单位数量。",
        "build_costs.column_total_cost": "总成本",
        "build_costs.column_total_cost_help": "制造这些单位的总成本。",
        "build_costs.column_cost_per_unit": "单件成本",
        "build_costs.column_cost_per_unit_help": "该物品的单件制造成本。",
        "build_costs.column_material_cost": "材料成本",
        "build_costs.column_material_cost_help": "总材料成本。",
        "build_costs.column_total_job_cost": "总工单费",
        "build_costs.column_total_job_cost_help": "包含设施税、SCC 附加费和系统成本指数的总工单费。",
        "build_costs.column_facility_tax": "设施税",
        "build_costs.column_facility_tax_help": "设施税成本。",
        "build_costs.column_scc_surcharge": "SCC 附加费",
        "build_costs.column_scc_surcharge_help": "SCC 附加费成本。",
        "build_costs.column_system_cost_index": "成本指数",
        "build_costs.column_rigs": "插装",
        "build_costs.column_rigs_help": "该建筑安装的插装。",
        "build_costs.column_comparison_cost": "比较成本",
        "build_costs.column_comparison_cost_help": "与所选建筑总成本的差值。",
        "build_costs.column_comparison_cost_per_unit": "比较单件成本",
        "build_costs.column_comparison_cost_per_unit_help": "与所选建筑单件成本的差值。",
        "build_costs.column_material_help": "所需材料名称。",
        "build_costs.column_quantity": "数量",
        "build_costs.column_quantity_help": "所需材料数量。",
        "build_costs.column_volume_per_unit": "单件体积",
        "build_costs.column_volume_per_unit_help": "每单位材料的体积（m3）。",
        "build_costs.column_total_volume": "总体积",
        "build_costs.column_total_volume_help": "该材料的总体积（m3）。",
        "build_costs.column_unit_price": "单价",
        "build_costs.column_unit_price_help": "每单位材料成本（ISK）。",
        "build_costs.column_total_cost_materials_help": "该材料的总成本（ISK）。",
        "build_costs.column_percent_total": "总成本占比",
        "build_costs.column_percent_total_help": "该材料占总材料成本的比例。",
        "build_costs.data_source_description": (
            "已从市场数据库直接加载缓存的制造成本。使用侧边栏按类别、分组和物品筛选数据。"
        ),
        "build_costs.quantity_label": "数量",
        "build_costs.quantity_help": "应用于已存储单件制造成本的倍数。",
        "build_costs.no_cost_data": (
            "当前市场数据库中没有存储的制造成本数据。请运行后端制造成本采集任务并同步市场数据库，然后重新加载此页面。"
        ),
        "build_costs.no_cost_data_for_item": "未找到 type_id {type_id} 的存储制造成本数据。",
        "build_costs.db_summary": (
            "这是 {item_name} 的已缓存制造数据。数量：{quantity}，缓存的 ME：{me}，缓存的 runs：{runs}，type_id：{type_id}。"
        ),
        "build_costs.metric_build_time_per_unit": "单件制造时间",
        "build_costs.metric_total_build_time": "总制造时间",
        "build_costs.cost_updated": "存储制造成本最后更新于：{fetched_at}",
        "build_costs.detail_header": "已存储制造成本",
        "build_costs.group_catalog_header": "{group_name} 的已存储制造成本",
        "build_costs.not_available": "N/A",
        "build_costs.column_build_time_per_unit": "单件制造时间",
        "build_costs.column_total_build_time": "总制造时间",
        "build_costs.column_cached_me": "缓存 ME",
        "build_costs.column_cached_runs": "缓存 Runs",
        "build_costs.column_fetched_at": "抓取时间",
    },
    "de": {
        "pricer.stock.status": "Bestandsstatus",
        "pricer.stock.critical": "Kritisch niedrig",
        "pricer.stock.understocked": "Unterbestand",
        "pricer.stock.healthy": "Gesund",
        "market_stats.thirty_day_market_stats": "30-Tage-Marktstatistik (zum Einklappen klicken)",
        "app.page_title": "WinterCo Märkte",
        "app.language_label": "Sprache",
        "nav.section.market_stats": "Marktstatistiken",
        "nav.section.analysis_tools": "Analysewerkzeuge",
        "nav.section.data": "Daten",
        "nav.page.market_stats": "📈Marktstatistiken",
        "nav.page.low_stock": "⚠️Niedriger Bestand",
        "nav.page.import_helper": "📦Importhilfe",
        "nav.page.builder_helper": "🔨Builder Helper",
        "nav.page.doctrine_status": "⚔️Doktrinstatus",
        "nav.page.doctrine_report": "📝Doktrinbericht",
        "nav.page.build_costs": "🏗️Produktionskosten",
        "nav.page.pricer": "🏷️Preisrechner",
        "nav.page.downloads": "📥Downloads",
        "nav.page.market_dashboard": "📊 Dashboard",
        "dashboard.title": "{market_name} Markt-Dashboard",
        "dashboard.market_overview": "Markt\u00fcbersicht",
        "dashboard.commodity_tables": "Rohstofftabellen",
        "dashboard.market_activity": "Marktaktivit\u00e4t",
        "dashboard.kpi_total_market_value": "Gesamtmarktwert",
        "dashboard.kpi_active_sell_orders": "Aktive Verkaufsauftr\u00e4ge",
        "dashboard.kpi_active_buy_orders": "Aktive Kaufauftr\u00e4ge",
        "dashboard.kpi_items_listed": "Gelistete Artikel",
        "dashboard.kpi_last_updated": "Zuletzt aktualisiert",
        "dashboard.doctrine_ships": "Doktrin-Schiffe \u2014 Bestand vs Ziel",
        "dashboard.popular_modules": "Beliebte Module \u2014 Nachfrage & Preise",
        "dashboard.column_target": "Ziel",
        "dashboard.column_ship_hulls": "Schiffsh\u00fcllen",
        "dashboard.column_fits_available": "Fits verf.",
        "dashboard.column_status": "Status",
        "dashboard.column_target_pct": "% Fit-Ziel",
        "dashboard.column_qty_needed": "Ben\u00f6tigt",
        "dashboard.column_fits": "Fits",
        "dashboard.doctrine_modules": "Doktrin-Module \u2014 Bestand & Ziele",
        "dashboard.filter_label": "Filter",
        "dashboard.filter_low_stock": "Niedriger Bestand",
        "dashboard.filter_all": "Alle",
        "dashboard.filter_showing": "Anzeige:",
        "dashboard.shortcut_key": "Zeilenschaltflächen: {market_icon} öffnet {market_stats} · {doctrine_icon} öffnet {doctrine_status}",
        "doctrine_status.module_filter_banner": "Zeige Fits, die **{module_name}** verwenden ({fit_count} Fits)",
        "nav.back_to_dashboard": "← Dashboard",
        "doctrine_status.ship_filter_banner": "Zeige **{ship_name}** ({fit_count} Fits)",
        "doctrine_status.show_all_fits": "✕ Alle Fits anzeigen",
        "doctrine_status.module_filter_unavailable": "Keine Fit-Informationen für Modul-ID {module_id} verfügbar. Der Modulfilter kann nicht angewendet werden.",
        "doctrine_status.title": "Doktrinstatus von {market_name}",
        "doctrine_status.tab_market_stock": "Marktbestand",
        "doctrine_status.tab_fit_details": "Fit-Details",
        "doctrine_status.show_fit_details": "Fit-Details anzeigen",
        "doctrine_status.low_stock_modules": "Module mit niedrigem Bestand",
        "doctrine_status.no_fits": "Keine Doktrin-Fits in der Datenbank gefunden.",
        "doctrine_status.selected_items_help": (
            "Klicken Sie auf das Kopiersymbol, um die ausgewählten Elemente in die Zwischenablage im "
            "Format Eve Multibuy/JEve Assets Stockpiles zu kopieren."
        ),
        "doctrine_report.subtitle": "Marktstatus von {market_name} nach Flottendoktrin",
        "doctrine_report.no_data": "Keine Daten zum Anzeigen",
        "doctrine_report.metric_total_fits": "Verfügbare Fits gesamt",
        "doctrine_report.metric_total_hulls": "Rümpfe gesamt",
        "doctrine_report.metric_avg_target_pct": "Durchschnittliches Ziel %",
        "doctrine_report.role_dps": "💥 **DPS** - Primäre DPS-Schiffe",
        "doctrine_report.role_logi": "🏥 **Logi** - Logistikschiffe",
        "doctrine_report.role_links": "📡 **Links** - Kommandoschiffe",
        "doctrine_report.role_support": "🛠️ **Support** - EWAR, Tackle und andere Unterstützungsschiffe",
        "doctrine_report.stock_status": "Bestandsstatus",
        "doctrine_report.stock_status_summary": (
            "*Zusammenfassung des Bestandsstatus der drei Module mit dem niedrigsten Bestand für jedes "
            "Schiff in der ausgewählten Doktrin. Zahlen in Klammern zeigen, wie viele Fits mit dem "
            "aktuellen Bestand unterstützt werden können. Verwende die Kontrollkästchen für den CSV-Export.*"
        ),
        "doctrine_report.fit_id": "Fit-ID",
        "doctrine_report.target": "Ziel",
        "doctrine_report.no_target_found": "Kein Ziel für diesen Fit gefunden",
        "doctrine_report.equivalent_stock_caption": "🔄 Bestand enthält äquivalente Module",
        "doctrine_report.no_fits": "Keine Doktrin-Fits in der Datenbank gefunden.",
        "doctrine_report.select_doctrine": "Doktrin auswählen",
        "doctrine_report.target_multiplier": "Zielmultiplikator",
        "doctrine_report.target_multiplier_help": (
            "Dieser Multiplikator wird auf den Zielwert jedes Fits angewendet. Damit kann das Ziel "
            "aggressiver oder konservativer gesetzt werden. Der Standardwert ist 1.0."
        ),
        "doctrine_report.current_target_multiplier": "Aktueller Zielmultiplikator: {value}",
        "doctrine_report.ship_image_not_available": "🚀 Schiffsbild nicht verfügbar",
        "doctrine_report.doctrine_id": "Doktrin-ID: {doctrine_id}",
        "doctrine_report.selected_items": "Ausgewählte Elemente",
        "doctrine_report.modules_label": "Module:",
        "doctrine_report.no_items_selected": "Keine Elemente ausgewählt",
        "doctrine_report.export_options": "Exportoptionen",
        "doctrine_report.download_csv": "📥 CSV herunterladen",
        "doctrine_report.clear_selection": "🗑️ Auswahl löschen",
        "doctrine_report.column_target_pct": "Ziel %",
        "doctrine_report.column_target": "Ziel",
        "doctrine_report.column_target_help": "Anzahl der Fits, die für den Bestand benötigt werden.",
        "doctrine_report.column_daily_sales": "Tägliche Verkäufe",
        "doctrine_report.column_daily_sales_help": "Durchschnittliche tägliche Verkäufe der letzten 30 Tage.",
        "doctrine_report.column_group_help": "Schiffsgruppe.",
        "doctrine_report.column_ship": "Schiff",
        "doctrine_report.column_ship_help": "Schiffsname.",
        "doctrine_report.column_ship_id_help": "Schiffstyp-ID.",
        "doctrine_report.column_fit_id": "Fit-ID",
        "doctrine_report.column_fit_id_help": "Doktrin-Fit-ID.",
        "doctrine_report.column_price_help": "Preis des Schiffs.",
        "doctrine_report.column_total_cost": "Gesamtkosten",
        "doctrine_report.column_total_cost_help": "Gesamtkosten des Fits.",
        "common.market_hub": "Markthub",
        "common.select": "Auswählen",
        "common.item": "Artikel",
        "common.category": "Kategorie",
        "common.group": "Gruppe",
        "common.price": "Preis",
        "low_stock.title": "Werkzeug für niedrigen Bestand von {market_name}",
        "low_stock.description": (
            "Diese Seite zeigt Artikel mit niedrigem Marktbestand. Die Spalte **Days Remaining** zeigt, "
            "wie viele Verkaufstage der aktuelle Bestand auf Basis des historischen Durchschnitts trägt. "
            "Die Spalte **Used In Fits** zeigt die Doktrinschiffe, die den Artikel verwenden, und wie viele "
            "Fits vom aktuellen Bestand unterstützt werden."
        ),
        "low_stock.filters_header": "Filter",
        "low_stock.filters_help": "Verwende die folgenden Filter, um die Ansicht anzupassen.",
        "low_stock.item_type_filters": "Artikelfilter",
        "low_stock.doctrine_only": "Nur Doktrinartikel",
        "low_stock.doctrine_only_help": "Nur Artikel anzeigen, die in einer Doktrin verwendet werden.",
        "low_stock.tech2_only": "Nur Tech-II-Artikel",
        "low_stock.tech2_only_help": "Nur Tech-II-Artikel anzeigen (metaGroupID=2).",
        "low_stock.faction_only": "Nur Fraktionsartikel",
        "low_stock.faction_only_help": "Nur Fraktionsartikel anzeigen (metaGroupID=4).",
        "low_stock.category_filter": "Kategoriefilter",
        "low_stock.select_categories": "Kategorien auswählen",
        "low_stock.select_categories_help": "Eine oder mehrere Kategorien zum Filtern auswählen.",
        "low_stock.doctrine_fit_filter": "Doktrin-/Fit-Filter",
        "low_stock.select_doctrine": "Doktrin auswählen",
        "low_stock.select_doctrine_help": "Nur Artikel einer bestimmten Doktrin anzeigen.",
        "low_stock.select_fit": "Fit auswählen",
        "low_stock.select_fit_help": "Nur Artikel eines bestimmten Fits anzeigen.",
        "low_stock.days_filter": "Filter für verbleibende Tage",
        "low_stock.max_days_remaining": "Maximale verbleibende Tage",
        "low_stock.max_days_remaining_help": "Nur Artikel mit gleicher oder geringerer Tageszahl anzeigen.",
        "low_stock.metric_critical": "Kritische Artikel (≤3 Tage)",
        "low_stock.metric_low": "Artikel mit niedrigem Bestand (3-7 Tage)",
        "low_stock.metric_total": "Gefilterte Artikel gesamt",
        "low_stock.subheader_fit": "Niedriger Bestand: {ship_name}",
        "low_stock.subheader_doctrine": "Niedriger Bestand: {doctrine_name}",
        "low_stock.subheader_all": "Artikel mit niedrigem Bestand",
        "low_stock.column_select_help": "Markiere Artikel für den CSV-Download.",
        "low_stock.column_item_help": "Name des Artikels.",
        "low_stock.column_volume_remaining": "Rest",
        "low_stock.column_volume_remaining_help": "Aktuell verfügbare Gesamtmenge auf dem Markt.",
        "low_stock.column_fits": "Fits",
        "low_stock.column_fits_help": "Gesamtzahl der Fits, die mit diesem Bestand gebaut werden können.",
        "low_stock.column_days": "Tage",
        "low_stock.column_days_help": "Verbleibende Bestandstage basierend auf historischen Durchschnittsverkaufen.",
        "low_stock.column_avg_vol": "Durchschn. Vol.",
        "low_stock.column_avg_vol_help": "Durchschnittliches Tagesvolumen der letzten 30 Tage.",
        "low_stock.column_used_in_fits": "Verwendet in Fits",
        "low_stock.column_used_in_fits_help": "Doktrinschiffe, die diesen Artikel verwenden.",
        "low_stock.column_category_help": "Kategorie des Artikels.",
        "low_stock.column_group_help": "Gruppe des Artikels.",
        "low_stock.export_header": "Ausgewählte Artikel exportieren",
        "low_stock.reset_selections": "Auswahl zurücksetzen",
        "low_stock.reset_selections_help": "Alle markierten Zeilen und den Export unten löschen.",
        "low_stock.export_no_selection": "Wähle eine oder mehrere Zeilen aus, um den Export zu aktivieren.",
        "low_stock.export_qty_caption": (
            "Die Mengen füllen jeden Artikel auf {days} Tage Bestand auf "
            "(durchschn. Tagesvolumen × {days} − aktueller Bestand)."
        ),
        "low_stock.chart_section": "Verbleibende Tage nach Artikel",
        "low_stock.chart_title": "Verbleibende Bestandstage",
        "low_stock.chart_days_label": "Verbleibende Tage",
        "low_stock.chart_critical_level": "Kritisches Niveau (3 Tage)",
        "builder_helper.title": "Builder Helper",
        "builder_helper.description": (
            "Herstellungskostenanalyse vs. Marktpreis für eine feste Artikelliste. "
            "Herstellungskosten werden aus dem lokal synchronisierten Builder-Kostenkatalog gelesen. "
            "ISK/Stunde = (Marktverkauf − Herstellungskosten) ÷ Herstellungszeit × 3600."
        ),
        "import_helper.title": "Importhilfe für {market_name}",
        "import_helper.description": (
            "Finde Artikel, bei denen der lokale Marktpreis deutlich über dem Jita-Verkaufspreis liegt. "
            "Der 30-Tage-Gewinn verwendet "
            "`(Lokaler Preis - Jita Sell) * durchschnittliches Tagesvolumen * 30`, der RRP verwendet "
            "`Jita Sell * (1 + Aufschlag)` und Cap Utilis verwendet "
            "`((Lokaler Preis - Jita Sell) - Versandkosten) / Jita Sell`."
        ),
        "import_helper.caption_green": "Gruen",
        "import_helper.caption_grey": "Grau",
        "import_helper.caption_estimated_price": (
            "{color_label} markierte Zellen zeigen geschaetzte lokale Preise mit 140 % "
            "des Jita-Sell-Preises (keine lokalen Verkaufsorders)"
        ),
        "import_helper.caption_floored_volume": (
            "{color_label} markierte Zellen zeigen auf 0.5 gesetztes 30D-Volumen "
            "(unzureichende Historie)"
        ),
        "import_helper.filters_header": "Filter",
        "import_helper.categories": "Kategorien",
        "import_helper.categories_help": "Die Tabelle auf eine oder mehrere Kategorien beschränken.",
        "import_helper.search_items": "Artikel suchen",
        "import_helper.search_items_help": "Namensfilter ohne Beachtung der Groß-/Kleinschreibung.",
        "import_helper.profitable_only": "Nur positiver Gewinn",
        "import_helper.profitable_only_help": "Artikel ausblenden, deren lokaler Preis nicht über Jita Sell liegt.",
        "import_helper.min_capital_utilis": "Minimale Kapitaleffizienz",
        "import_helper.min_capital_utilis_help": "0.10 bedeutet mindestens 10 % Kapitaleffizienz nach Versand.",
        "import_helper.min_turnover_30d": "Minimaler 30D-Umsatz",
        "import_helper.min_turnover_30d_help": "Artikel mit geringerem 30-Tage-Umsatz ausblenden.",
        "import_helper.shipping_cost_per_m3": "Versandkosten pro m3",
        "import_helper.shipping_cost_per_m3_help": (
            "Wird für die Versandkostenberechnung verwendet. Der Standardwert kommt aus settings.toml."
        ),
        "import_helper.markup_margin": "Aufschlag",
        "import_helper.markup_margin_help": "Wird für den RRP verwendet. 0.20 bedeutet 20 % über Jita Sell.",
        "import_helper.metric_total_items": "Artikel gesamt",
        "import_helper.metric_profitable_items": "Profitable Artikel",
        "import_helper.metric_avg_capital_utilis": "Durchschn. Kapitaleffizienz",
        "import_helper.column_item_help": "Lokalisierter Artikelname, falls verfügbar.",
        "import_helper.column_rrp_help": "Empfohlener Verkaufspreis basierend auf Jita Sell und Aufschlag.",
        "import_helper.column_jita_sell_help": "Jita-Verkaufspreis.",
        "import_helper.column_jita_buy_help": "Jita-Kaufpreis.",
        "import_helper.column_shipping_help": (
            "Berechnet als Artikelgröße in m3 multipliziert mit {shipping_cost_per_m3}."
        ),
        "import_helper.column_profit_30d_help": "Berechnet als (lokaler Preis - Jita-Verkaufspreis) mal Tagesvolumen mal 30.",
        "import_helper.column_turnover_30d_help": "In 30 Tagen verkaufte Einheiten multipliziert mit Jita Sell.",
        "import_helper.column_volume_30d_help": "Berechnet als durchschnittliches Tagesvolumen mal 30.",
        "import_helper.column_capital_utilis_help": "Berechnet als ((lokaler Preis - Jita Sell) - Versand) geteilt durch Jita Sell.",
        "import_helper.column_rrp": "RRP",
        "import_helper.column_jita_sell": "Jita Sell",
        "import_helper.column_jita_buy": "Jita Buy",
        "import_helper.column_shipping": "Versand",
        "import_helper.column_profit_30d": "30D Gewinn",
        "import_helper.column_turnover_30d": "30D Umsatz",
        "import_helper.column_volume_30d": "30D Volumen",
        "import_helper.column_capital_utilis": "Kapitaleffizienz",
        "builder_helper.filters_header": "Filter",
        "builder_helper.categories": "Kategorien",
        "builder_helper.categories_help": "Die Tabelle auf eine oder mehrere Kategorien beschränken.",
        "builder_helper.search_items": "Artikel suchen",
        "builder_helper.search_items_help": "Namensfilter ohne Beachtung der Groß-/Kleinschreibung.",
        "builder_helper.loading": "Builder-Daten werden geladen…",
        "builder_helper.error_loading_data": "Builder-Daten konnten nicht geladen werden. Prüfen Sie die lokale Datenbank und versuchen Sie es erneut.",
        "builder_helper.no_data": "Keine Builder-Daten verfügbar.",
        "builder_helper.price_basis_label": "Rentabilität basiert auf",
        "builder_helper.price_basis_avg": "Durchschnittspreis (30 Tage)",
        "builder_helper.price_basis_current": "Aktueller Preis",
        "builder_helper.metric_items": "Artikel",
        "builder_helper.metric_with_build_cost": "Mit Herstellungskosten",
        "builder_helper.metric_profitable": "Rentabel (vs. lokaler Verkauf)",
        "builder_helper.column_item_name": "Artikelname",
        "builder_helper.column_item_name_help": "Typname des Artikels.",
        "builder_helper.column_category": "Kategorie",
        "builder_helper.column_category_help": "Artikelkategorie.",
        "builder_helper.column_group": "Gruppe",
        "builder_helper.column_group_help": "Artikelgruppe.",
        "builder_helper.column_market_sell_price": "Markt Verkauf",
        "builder_helper.column_market_sell_price_help": "Niedrigster Verkaufspreis auf dem lokalen Markt (4-HWWF). Fällt auf Jita × 1,4 zurück, wenn keine lokalen Verkaufsorders vorhanden sind.",
        "builder_helper.column_jita_sell_price": "Jita Sell",
        "builder_helper.column_jita_sell_price_help": "Jita-Verkaufspreis (Fuzzwork).",
        "builder_helper.column_build_cost": "Herstellungskosten",
        "builder_helper.column_build_cost_help": "Gesamte Herstellungskosten pro Einheit aus dem gespeicherten Builder-Kostenkatalog (ME10/TE10, Sotiyo, Null-sec).",
        "builder_helper.column_cap_utils": "Kapitaleffizienz",
        "builder_helper.column_cap_utils_help": "(Markt Verkauf − Herstellungskosten) ÷ Herstellungskosten",
        "builder_helper.column_isk_per_hour": "ISK/Stunde",
        "builder_helper.column_isk_per_hour_help": "(Marktverkauf − Herstellungskosten) ÷ Herstellungszeit × 3600.",
        "builder_helper.column_profit_30d": "30D Gewinn",
        "builder_helper.column_profit_30d_help": "(Markt Verkauf − Herstellungskosten) × 30D Volumen",
        "builder_helper.column_turnover_30d": "30D Umsatz",
        "builder_helper.column_turnover_30d_help": "Jita Sell × 30D Volumen",
        "builder_helper.column_volume_30d": "30D Volumen",
        "builder_helper.column_volume_30d_help": "Gesamthandelvolumen der letzten 30 Tage.",
        "builder_helper.footer": "Herstellungskosten stammen aus dem synchronisierten Builder-Kostenkatalog — Sotiyo / Null-sec / Systemkostenbonus −50% / Herstellungsindex 3% / keine Gebühren. ME und Runs variieren je nach Tier (T1: ME10 / 10 Runs; T2 Module/Drohnen/Munition: ME0–4 / 5–10 Runs; T2 Schiffe: ME3 / 3 Runs). Markt Verkauf fällt auf Jita × 1,4 zurück, wenn keine lokalen Verkaufsorders vorhanden sind.",
        "pricer.title": "Winter Coalition Bewerter",
        "pricer.description": "Bewerte Items und Fittings anhand von Jita- und {market_name}-Marktdaten.",
        "pricer.input_section": "Eingabe",
        "pricer.input_placeholder": (
            "Items hier in einem der folgenden Formate einfügen:\n\n"
            "EFT-Fitting:\n"
            "[Hurricane, PVP Fit]\n"
            "Damage Control II\n"
            "1600mm Steel Plates II\n"
            "...\n\n"
            "Tabulator-getrennt (Item zuerst):\n"
            "Tritanium\t10000\n"
            "Pyerite\t5000\n\n"
            "Tabulator-getrennt (Menge zuerst):\n"
            "10000\tTritanium\n"
            "5000\tPyerite"
        ),
        "pricer.input_label": "EFT-Fitting oder Itemliste einfügen:",
        "pricer.price_items": "Items bewerten",
        "pricer.fetching_prices": "Preise werden abgerufen...",
        "pricer.format_label": "Format",
        "pricer.format_multibuy": "Multibuy/Itemliste",
        "pricer.totals": "Summen",
        "pricer.column_icon": "Icon",
        "pricer.column_icon_help": "Item-Icon.",
        "pricer.column_type_id_help": "Typ-ID.",
        "pricer.column_item_help": "Itemname.",
        "pricer.column_qty": "Menge",
        "pricer.column_qty_help": "Menge.",
        "pricer.column_slot": "Slot",
        "pricer.column_slot_help": "Slot-Typ.",
        "pricer.column_local_sell": "{market_name} Verkauf",
        "pricer.column_local_sell_help": "Mindestverkaufspreis je Einheit auf {market_name}.",
        "pricer.column_local_sell_volume": "{market_name} Vol",
        "pricer.column_local_sell_volume_help": "Verkaufsvolumen auf {market_name}.",
        "pricer.column_jita_sell": "Jita Verkauf",
        "pricer.column_jita_sell_help": "Jita-Verkaufspreis je Einheit.",
        "pricer.column_jita_buy": "Jita Kauf",
        "pricer.column_jita_buy_help": "Jita-Kaufpreis je Einheit.",
        "pricer.column_jita_sell_total": "Jita Verkauf gesamt",
        "pricer.column_jita_sell_total_help": "Gesamter Jita-Verkaufswert.",
        "pricer.column_jita_buy_total": "Jita Kauf gesamt",
        "pricer.column_jita_buy_total_help": "Gesamter Jita-Kaufwert.",
        "pricer.column_local_buy": "{market_name} Kauf",
        "pricer.column_local_buy_help": "Maximaler Kaufpreis je Einheit auf {market_name}.",
        "pricer.column_local_sell_total": "{market_name} Verkauf gesamt",
        "pricer.column_local_sell_total_help": "Gesamter Verkaufswert auf {market_name}.",
        "pricer.column_local_buy_total": "{market_name} Kauf gesamt",
        "pricer.column_local_buy_total_help": "Gesamter Kaufwert auf {market_name}.",
        "pricer.column_volume": "Vol (m³)",
        "pricer.column_volume_help": "Volumen je Einheit in m³.",
        "pricer.column_total_volume": "Gesamtvol. (m³)",
        "pricer.column_total_volume_help": "Gesamtvolumen (Menge × Volumen).",
        "pricer.column_category_help": "Itemkategorie.",
        "pricer.column_avg_daily_volume": "Ø/Tag",
        "pricer.column_avg_daily_volume_help": "Durchschnittliches Tagesvolumen (30 Tage).",
        "pricer.column_days_of_stock": "Tage Bestand",
        "pricer.column_days_of_stock_help": "Verbleibender Bestand in Tagen basierend auf dem Durchschnittsabsatz.",
        "pricer.column_is_doctrine_help": "Item wird in Doktrin-Fittings verwendet.",
        "pricer.column_doctrine_ships_help": "Doktrin-Schiffe, die dieses Item nutzen.",
        "pricer.metric_local_sell_help": "Gesamtwert zu Verkaufspreisen auf {market_name}.",
        "pricer.metric_local_buy_help": "Gesamtwert zu Kaufpreisen auf {market_name}.",
        "pricer.metric_jita_sell_help": "Gesamtwert zu Jita-Verkaufspreisen.",
        "pricer.metric_jita_buy_help": "Gesamtwert zu Jita-Kaufpreisen.",
        "pricer.total_volume_label": "Gesamtvolumen",
        "pricer.items": "Items",
        "pricer.display": "Anzeige",
        "pricer.display_item_prices": "Einzelpreise",
        "pricer.display_total_prices": "Gesamtpreise",
        "pricer.display_help": "Zwischen Einzel- und Gesamtpreisen umschalten.",
        "pricer.show_jita_prices": "Jita-Preise anzeigen",
        "pricer.show_stock_metrics": "Bestandskennzahlen anzeigen",
        "pricer.show_stock_metrics_help": "Durchschnittliches Tagesvolumen und Bestandstage anzeigen.",
        "pricer.highlight_doctrine_items": "Doktrin-Items hervorheben",
        "pricer.highlight_doctrine_items_help": "Items hervorheben, die in Doktrin-Fittings verwendet werden.",
        "pricer.show_targets": "Doktrin-Ziele anzeigen",
        "pricer.show_targets_help": "Zeigt für jedes Item das Doktrin-Ziel und den lokalen Bestand in Prozent dieses Ziels.",
        "pricer.column_target": "Ziel",
        "pricer.column_target_help": "Doktrin-Ziel für dieses Item: MAX(Menge pro Fitting × Fitting-Ziel) über alle Fittings, die es verwenden. Leer, wenn kein Doktrin-Fitting auf diesem Markt das Item verwendet.",
        "pricer.column_pct_of_target": "% vom Ziel",
        "pricer.column_pct_of_target_help": "Lokaler Bestand in Prozent des Doktrin-Ziels.",
        "pricer.filter.label": "Filter",
        "pricer.filter.below_target": "Unter Ziel",
        "pricer.filter.above_jita": "Über {pct}% des Jita-Preises",
        "pricer.filter.no_matches": "Keine Items entsprechen den gewählten Filtern.",
        "pricer.targets_unavailable": "Doktrin-Ziele konnten nicht geladen werden. Die Ziel-Spalten und der Filter „Unter Ziel“ sind ausgeblendet.",
        "pricer.issues": "Probleme",
        "pricer.unpriced_items": "⚠️ {count} Items konnten nicht bewertet werden",
        # Janice-style appraisal card layout
        "pricer.appraisal.title": "Bewertung - {fit_name} @ {market_name}",
        "pricer.appraisal.title_empty": "Neue Bewertung — EFT-Fit oder Itemliste einfügen",
        "pricer.appraisal.label_created": "Erstellt",
        "pricer.appraisal.label_priced_at": "Bewertet auf",
        "pricer.appraisal.label_volume": "Volumen",
        "pricer.appraisal.label_buy": "Kauf",
        "pricer.appraisal.label_split": "Split",
        "pricer.appraisal.label_sell": "Verkauf",
        "pricer.appraisal.fit_name_default": "Multibuy",
        "pricer.appraisal.action_download": "📥 CSV herunterladen",
        "pricer.appraisal.action_reset": "🔄 Zurücksetzen",
        # Fit Availability
        "pricer.fits.section_header": "Fit-Verfügbarkeit",
        "pricer.fits.headline_unit": "Fits verfügbar",
        "pricer.fits.headline_zero_label": "Aus dem aktuellen Bestand sind keine Fits verfügbar",
        "pricer.fits.metric_items_in_fit": "Items im Fit",
        "pricer.fits.metric_bottleneck": "Engpass-Items",
        "pricer.fits.metric_total_isk": "Gesamtkosten @ lokaler Verkauf",
        "pricer.fits.toggle_equivalents": "Fraktions-Äquivalente nutzen",
        "pricer.fits.toggle_equivalents_help": (
            "Bestand über fraktions-äquivalente Module bündeln (z. B. alle Heavy-Pulse-Laser-II-Varianten)."
        ),
        "pricer.fits.equivalents_unavailable": (
            "Äquivalentsuche nicht verfügbar; Rohbestand wird verwendet."
        ),
        "pricer.fits.bottleneck_caption": (
            "Engpass: {name} — vorhanden {stock}, benötigt {required} je Fit."
        ),
        "pricer.fits.callout_zero": "Keine Fits verfügbar. Begrenzende Items:",
        "pricer.fits.callout_low": "Nur {count} Fits verfügbar. Begrenzende Items:",
        "pricer.fits.callout_more": "+{count} weitere",
        "pricer.fits.column_required": "Pro Fit",
        "pricer.fits.column_in_stock": "Bestand",
        "pricer.fits.column_fits_possible": "Fits",
        "pricer.fits.column_status": "Status",
        "pricer.fits.column_equivalents": "🔄",
        "pricer.fits.column_equivalents_help": "Bestand enthält fraktions-äquivalente Module.",
        "pricer.fits.total_isk_partial": "(teilweise: {count} Item ohne Preis)",
        "pricer.fits.total_isk_partial_plural": "(teilweise: {count} Items ohne Preis)",
        "pricer.fits.stock_unknown_warning": (
            "{count} Item hat unbekannten Bestand (keine lokalen Marktdaten); verfügbare Fits können zu niedrig sein."
        ),
        "pricer.fits.stock_unknown_warning_plural": (
            "{count} Items haben unbekannten Bestand (keine lokalen Marktdaten); verfügbare Fits können zu niedrig sein."
        ),
        "pricer.jita_provider_failed": (
            "Jita-Preise für {count} Item(s) nicht verfügbar; deren Jita-Spalten zeigen 0."
        ),
        "pricer.error_processing": (
            "Bewertung fehlgeschlagen. Eingabeformat prüfen und erneut versuchen; "
            "Details stehen im Anwendungslog."
        ),
        "build_costs.title": "Produktionskostenrechner",
        "build_costs.category_label": "Kategorie auswählen",
        "build_costs.category_placeholder": "Schiff",
        "build_costs.category_help": "Kategorie auswählen, um Gruppen und Artikel zu filtern.",
        "build_costs.group_label": "Gruppe auswählen",
        "build_costs.item_label": "Artikel auswählen",
        "build_costs.runs_label": "Läufe",
        "build_costs.me_label": "ME",
        "build_costs.te_label": "TE",
        "build_costs.material_price_source_label": "Quelle für Materialpreise auswählen",
        "build_costs.material_price_source_help": (
            "Quelle der Materialpreise für die Berechnung. ESI Average ist der CCP-Durchschnitt "
            "im Industrie-Fenster, Jita Sell ist der niedrigste Verkaufspreis in Jita und Jita "
            "Buy der höchste Ankaufspreis in Jita."
        ),
        "build_costs.price_source_esi_average": "ESI Durchschnitt",
        "build_costs.price_source_jita_sell": "Jita Verkauf",
        "build_costs.price_source_jita_buy": "Jita Ankauf",
        "market_stats.mineral_price_comparison": "Mineralpreisvergleich",
        "market_stats.isotope_and_fuel_block_comparison": "Isotope und Treibstoffblöcke",
        "market_stats.pill_filter_label": "Kategoriefilter",
        "market_stats.pill_all": "Alle",
        "market_stats.pill_ships": "Schiffe",
        "market_stats.pill_doctrine_ships": "Doktrin-Schiffe",
        "market_stats.pill_modules": "Module",
        "market_stats.pill_materials": "Materialien",
        "build_costs.show_closed_structures_label": "Geschlossene Strukturen anzeigen",
        "build_costs.show_closed_structures_help": "Strukturen anzeigen, die nicht öffentlich zugänglich sind.",
        "build_costs.recalculate_for_structure": "Neu berechnen, um die Kosten für {structure} zu sehen.",
        "build_costs.structure_compare_label": "Strukturen",
        "build_costs.structure_compare_placeholder": "Alle Strukturen",
        "build_costs.structure_compare_help": (
            "Wähle eine Struktur, mit der die Baukosten verglichen werden sollen. Leer lassen, "
            "um alle Strukturen anzuzeigen."
        ),
        "build_costs.parameters_changed": (
            "⚠️ Parameter wurden geändert. Klicke auf 'Neu berechnen', um die Ergebnisse zu aktualisieren."
        ),
        "build_costs.calculate": "Berechnen",
        "build_costs.recalculate": "Neu berechnen",
        "build_costs.calculate_help": "Klicke, um die Kosten für den ausgewählten Artikel zu berechnen.",
        "build_costs.industry_indexes_last_updated": "Industrieindizes zuletzt aktualisiert: {timestamp}",
        "build_costs.progress_start": "Daten von {total} Strukturen werden geladen...",
        "build_costs.progress_fetching": "Lade {current} von {total} Strukturen: {structure}",
        "build_costs.no_results": (
            "Keine Ergebnisse zurückgegeben. Wahrscheinlich gibt es ein Problem mit der externen "
            "Industrie-API. Bitte spater erneut versuchen."
        ),
        "build_costs.header": "Produktionskosten für {item_name}",
        "build_costs.summary": (
            "Produktionskosten für {item_name} mit {runs} Läufen, {me} ME, {te} TE und "
            "{price_source} als Materialpreisquelle (type_id: {type_id})"
        ),
        "build_costs.metric_build_cost_per_unit": "Baukosten pro Einheit",
        "build_costs.metric_build_cost_per_unit_help": "Basierend auf der günstigsten Struktur: {structure}",
        "build_costs.metric_total_build_cost": "Gesamte Baukosten",
        "build_costs.materials_job_cost": "**Materialien:** {materials} ISK | **Jobkosten:** {job_cost} ISK",
        "build_costs.market_price_summary": (
            "**{market_name}-Preis:** <span style='color: orange;'>{price} ISK</span> "
            "(Gewinn: {profit} ISK | {margin}%)"
        ),
        "build_costs.no_market_price": "Keine {market_name}-Preisdaten für diesen Artikel gefunden",
        "build_costs.jita_price_summary": (
            "**Jita-Preis:** <span style='color: orange;'>{price} ISK</span> "
            "(Gewinn: {profit} ISK | {margin}%)"
        ),
        "build_costs.no_jita_price": "Keine Jita-Preisdaten für diesen Artikel gefunden",
        "build_costs.super_note": (
            '<span style="font-weight: bold;">Hinweis:</span> '
            '<span style="color: orange;">Es werden nur Strukturen für Supercapital-Bau '
            "angezeigt.</span>"
        ),
        "build_costs.material_breakdown": "Materialaufschlüsselung",
        "build_costs.material_breakdown_for_structure": "Materialaufschlüsselung: {structure}",
        "build_costs.material_breakdown_selector": "Struktur für Materialaufschlüsselung auswählen",
        "build_costs.material_breakdown_selector_help": (
            "Wähle eine Struktur, um detaillierte Materialkosten und Mengen anzuzeigen."
        ),
        "build_costs.material_breakdown_missing": "Keine Daten für Struktur gefunden: {structure}",
        "build_costs.material_breakdown_summary": (
            "{item} Materialkosten: <span style='color: orange;'>**{cost} ISK**</span> "
            "(*{volume} m3*) - {price_source}"
        ),
        "build_costs.material_breakdown_tip": (
            "💡 **Tipp:** Diese Daten können über das Download-Symbol (⬇️) oben rechts in der Tabelle "
            "als CSV heruntergeladen werden."
        ),
        "build_costs.selected_structure": "Ausgewählte Struktur",
        "build_costs.empty_subheader": "WC Markets Produktionskostenrechner",
        "build_costs.empty_description": (
            "Wähle in der Seitenleiste Kategorie, Gruppe und Artikel aus, um Baukosten zu berechnen. "
            "Die Kosten werden für alle Strukturen in der Datenbank berechnet und nach Gesamtkosten "
            "sortiert. Optional kann mit einer bestimmten Struktur verglichen und die "
            "Materialaufschlüsselung angezeigt werden."
        ),
        "build_costs.tool_description": """
    - <span style="font-weight: bold; color: orange;">Laufe:</span> Anzahl der zu berechnenden Produktionslaufe.
    - <span style="font-weight: bold; color: orange;">ME:</span> Materialeffizienz der Blaupause. (Standard 0)
    - <span style="font-weight: bold; color: orange;">TE:</span> Zeiteffizienz der Blaupause. (Standard 0)
    - <span style="font-weight: bold; color: orange;">Materialpreisquelle:</span> Quelle der verwendeten Materialpreise.
        - *ESI Durchschnitt* - der CCP-Durchschnittspreis im Industrie-Fenster.
        - *Jita Verkauf* - der niedrigste Verkaufspreis in Jita.
        - *Jita Ankauf* - der hochste Ankaufspreis in Jita.
    - <span style="font-weight: bold; color: orange;">Struktur:</span> Struktur fur den Kostenvergleich. (optional)
    - <span style="font-weight: bold; color: orange;">Skills:</span> Alle Skills werden als Stufe 5 angenommen.
    """,
        "build_costs.no_buildable_items": (
            "Keine herstellbaren Artikel für Gruppe {group_name} gefunden. Möglicherweise fehlt "
            "eine SDE-Tabelle wie `industryActivityProducts`. Versuche einen Sync oder wähle "
            "eine andere Gruppe."
        ),
        "build_costs.load_items_error": "Artikel für die Gruppe konnten nicht geladen werden: {error}",
        "build_costs.invalid_selected_item": "Ausgewählter Artikel {item_name} ist nicht herstellbar",
        "build_costs.item_not_found": "Ausgewählter Artikel {item_name} wurde in der Typdatenbank nicht gefunden",
        "build_costs.invalid_item": "Ungültiger Artikel: {error}",
        "build_costs.select_valid_item": (
            "Ausgewählter Artikel {item_name} ist nicht herstellbar. Bitte wähle einen gültigen "
            "Artikel in der Seitenleiste."
        ),
        "build_costs.unknown_type": "Unbekannt ({type_id})",
        "build_costs.special_group_sovereignty_hub": "Souveränitäts-Hub",
        "build_costs.column_structure": "Struktur",
        "build_costs.column_structure_help": "Name der Struktur.",
        "build_costs.column_structure_type": "Typ",
        "build_costs.column_units": "Einheiten",
        "build_costs.column_units_help": "Anzahl der gebauten Einheiten.",
        "build_costs.column_total_cost": "Gesamtkosten",
        "build_costs.column_total_cost_help": "Gesamtkosten für die Produktion dieser Einheiten.",
        "build_costs.column_cost_per_unit": "Kosten pro Einheit",
        "build_costs.column_cost_per_unit_help": "Baukosten pro Einheit des Artikels.",
        "build_costs.column_material_cost": "Materialkosten",
        "build_costs.column_material_cost_help": "Gesamte Materialkosten.",
        "build_costs.column_total_job_cost": "Gesamte Jobkosten",
        "build_costs.column_total_job_cost_help": (
            "Gesamte Jobkosten inklusive Anlagensteuer, SCC-Aufschlag und Systemkostenindex."
        ),
        "build_costs.column_facility_tax": "Anlagensteuer",
        "build_costs.column_facility_tax_help": "Kosten der Anlagensteuer.",
        "build_costs.column_scc_surcharge": "SCC-Aufschlag",
        "build_costs.column_scc_surcharge_help": "Kosten des SCC-Aufschlags.",
        "build_costs.column_system_cost_index": "Kostenindex",
        "build_costs.column_rigs": "Rigs",
        "build_costs.column_rigs_help": "In der Struktur verbaute Rigs.",
        "build_costs.column_comparison_cost": "Vergleichskosten",
        "build_costs.column_comparison_cost_help": "Differenz zu den Gesamtkosten der ausgewählten Struktur.",
        "build_costs.column_comparison_cost_per_unit": "Vergleichskosten pro Einheit",
        "build_costs.column_comparison_cost_per_unit_help": (
            "Differenz zu den Kosten pro Einheit der ausgewählten Struktur."
        ),
        "build_costs.column_material_help": "Name des benötigten Materials.",
        "build_costs.column_quantity": "Menge",
        "build_costs.column_quantity_help": "Benotigte Materialmenge.",
        "build_costs.column_volume_per_unit": "Volumen/Einheit",
        "build_costs.column_volume_per_unit_help": "Volumen pro Materialeinheit (m3).",
        "build_costs.column_total_volume": "Gesamtvolumen",
        "build_costs.column_total_volume_help": "Gesamtvolumen dieses Materials (m3).",
        "build_costs.column_unit_price": "Einheitspreis",
        "build_costs.column_unit_price_help": "Kosten pro Materialeinheit (ISK).",
        "build_costs.column_total_cost_materials_help": "Gesamtkosten für dieses Material (ISK).",
        "build_costs.column_percent_total": "% des Gesamtwerts",
        "build_costs.column_percent_total_help": "Anteil an den gesamten Materialkosten.",
        "build_costs.data_source_description": (
            "Gespeicherte Baukosten werden direkt aus der Marktdatenbank geladen. "
            "Verwende die Seitenleiste, um die zwischengespeicherten Zeilen nach Kategorie, Gruppe und Artikel zu filtern."
        ),
        "build_costs.quantity_label": "Menge",
        "build_costs.quantity_help": "Multiplikator für die gespeicherten Baukosten pro Einheit.",
        "build_costs.no_cost_data": (
            "In dieser Marktdatenbank wurden keine gespeicherten Baukosten gefunden. "
            "Führe den Backend-Builder-Cost-Job aus und synchronisiere die Marktdatenbank, dann lade diese Seite neu."
        ),
        "build_costs.no_cost_data_for_item": (
            "Kein gespeicherter Baukosten-Datensatz für type_id {type_id} gefunden."
        ),
        "build_costs.db_summary": (
            "Gespeicherte Baudaten für {item_name}. Menge: {quantity}, zwischengespeichertes ME: {me}, "
            "zwischengespeicherte Läufe: {runs}, type_id: {type_id}."
        ),
        "build_costs.metric_build_time_per_unit": "Bauzeit pro Einheit",
        "build_costs.metric_total_build_time": "Gesamte Bauzeit",
        "build_costs.cost_updated": "Gespeicherte Baukosten zuletzt aktualisiert: {fetched_at}",
        "build_costs.detail_header": "Gespeicherte Baukosten",
        "build_costs.group_catalog_header": "Gespeicherte Baukosten in {group_name}",
        "build_costs.not_available": "N/A",
        "build_costs.column_build_time_per_unit": "Bauzeit / Einheit",
        "build_costs.column_total_build_time": "Gesamte Bauzeit",
        "build_costs.column_cached_me": "Gespeichertes ME",
        "build_costs.column_cached_runs": "Gespeicherte Läufe",
        "build_costs.column_fetched_at": "Abgerufen am",
    },
    "fr": {
        "pricer.stock.status": "État du stock",
        "pricer.stock.critical": "Stock critique",
        "pricer.stock.understocked": "Stock insuffisant",
        "pricer.stock.healthy": "Stock sain",
        "market_stats.thirty_day_market_stats": "Statistiques du marché sur 30 jours (cliquer pour replier)",
        "app.page_title": "Marchés WinterCo",
        "app.language_label": "Langue",
        "nav.section.market_stats": "Statistiques de marché",
        "nav.section.analysis_tools": "Outils d'analyse",
        "nav.section.data": "Données",
        "nav.page.market_stats": "📈Stats Marché",
        "nav.page.low_stock": "⚠️Stock Faible",
        "nav.page.import_helper": "📦Aide Import",
        "nav.page.builder_helper": "🔨Builder Helper",
        "nav.page.doctrine_status": "⚔️État Doctrine",
        "nav.page.doctrine_report": "📝Rapport Doctrine",
        "nav.page.build_costs": "🏗️Coûts Production",
        "nav.page.pricer": "🏷️Tarificateur",
        "nav.page.downloads": "📥T\u00e9l\u00e9chargements",
        "nav.page.market_dashboard": "📊 Tableau de bord",
        "dashboard.title": "Tableau de bord march\u00e9 {market_name}",
        "dashboard.market_overview": "Aper\u00e7u du march\u00e9",
        "dashboard.commodity_tables": "Tableaux des mati\u00e8res premi\u00e8res",
        "dashboard.market_activity": "Activit\u00e9 du march\u00e9",
        "dashboard.kpi_total_market_value": "Valeur totale du march\u00e9",
        "dashboard.kpi_active_sell_orders": "Ordres de vente actifs",
        "dashboard.kpi_active_buy_orders": "Ordres d\u0027achat actifs",
        "dashboard.kpi_items_listed": "Articles list\u00e9s",
        "dashboard.kpi_last_updated": "Derni\u00e8re mise \u00e0 jour",
        "dashboard.doctrine_ships": "Vaisseaux doctrine \u2014 Stock vs Objectif",
        "dashboard.popular_modules": "Modules populaires \u2014 Demande & Prix",
        "dashboard.column_target": "Objectif",
        "dashboard.column_ship_hulls": "Coques",
        "dashboard.column_fits_available": "Fits dispo.",
        "dashboard.column_status": "Statut",
        "dashboard.column_target_pct": "% Objectif fits",
        "dashboard.column_qty_needed": "Qt\u00e9 requise",
        "dashboard.column_fits": "Fits",
        "dashboard.doctrine_modules": "Modules de doctrine \u2014 Stock & Objectifs",
        "dashboard.filter_label": "Filtre",
        "dashboard.filter_low_stock": "Stock faible",
        "dashboard.filter_all": "Tout",
        "dashboard.filter_showing": "Affichage :",
        "dashboard.shortcut_key": "Boutons de ligne : {market_icon} ouvre {market_stats} · {doctrine_icon} ouvre {doctrine_status}",
        "doctrine_status.module_filter_banner": "Affichage des fits utilisant **{module_name}** ({fit_count} fits)",
        "nav.back_to_dashboard": "← Tableau de bord",
        "doctrine_status.ship_filter_banner": "Affichage de **{ship_name}** ({fit_count} fits)",
        "doctrine_status.show_all_fits": "✕ Afficher tous les fits",
        "doctrine_status.module_filter_unavailable": "Aucune information de fit disponible pour l'ID de module {module_id}. Le filtre de module ne peut pas être appliqué.",
        "doctrine_status.title": "\u00c9tat Doctrine {market_name}",
        "doctrine_status.tab_market_stock": "Stock Marche",
        "doctrine_status.tab_fit_details": "Details du Fit",
        "doctrine_status.show_fit_details": "Afficher les détails du fit",
        "doctrine_status.low_stock_modules": "Modules à Stock Faible",
        "doctrine_status.no_fits": "Aucun fit de doctrine trouvé dans la base de données.",
        "doctrine_status.selected_items_help": (
            "Cliquez sur l'icône de copie pour copier les objets sélectionnés dans le presse-papiers "
            "au format Eve Multibuy / JEve Assets stockpiles."
        ),
        "doctrine_report.subtitle": "État du marché de {market_name} par doctrine",
        "doctrine_report.no_data": "Aucune donnée à afficher",
        "doctrine_report.metric_total_fits": "Total fits disponibles",
        "doctrine_report.metric_total_hulls": "Total coques",
        "doctrine_report.metric_avg_target_pct": "Moyenne objectif %",
        "doctrine_report.role_dps": "💥 **DPS** - Vaisseaux DPS principaux",
        "doctrine_report.role_logi": "🏥 **Logi** - Vaisseaux logistiques",
        "doctrine_report.role_links": "📡 **Links** - Vaisseaux de commandement",
        "doctrine_report.role_support": "🛠️ **Support** - EWAR, tackle et autres soutiens",
        "doctrine_report.stock_status": "État du stock",
        "doctrine_report.stock_status_summary": (
            "*Résumé de l'état du stock des trois modules les plus faibles pour chaque vaisseau de la "
            "doctrine sélectionnée. Les nombres entre parenthèses indiquent combien de fits sont "
            "possibles avec le stock actuel. Utilisez les cases à cocher pour exporter en CSV.*"
        ),
        "doctrine_report.fit_id": "ID Fit",
        "doctrine_report.target": "Cible",
        "doctrine_report.no_target_found": "Aucune cible trouvée pour ce fit",
        "doctrine_report.equivalent_stock_caption": "🔄 Le stock inclut des modules equivalents",
        "doctrine_report.no_fits": "Aucun fit de doctrine trouvé dans la base de données.",
        "doctrine_report.select_doctrine": "Sélectionner une doctrine",
        "doctrine_report.target_multiplier": "Multiplicateur de cible",
        "doctrine_report.target_multiplier_help": (
            "Ce multiplicateur s'applique à la cible de chaque fit pour la rendre plus ou moins agressive. "
            "La valeur par défaut est 1.0."
        ),
        "doctrine_report.current_target_multiplier": "Multiplicateur de cible actuel : {value}",
        "doctrine_report.ship_image_not_available": "🚀 Image du vaisseau indisponible",
        "doctrine_report.doctrine_id": "Doctrine ID : {doctrine_id}",
        "doctrine_report.selected_items": "Objets sélectionnés",
        "doctrine_report.modules_label": "Modules :",
        "doctrine_report.no_items_selected": "Aucun objet sélectionné",
        "doctrine_report.export_options": "Options d'export",
        "doctrine_report.download_csv": "📥 Télécharger CSV",
        "doctrine_report.clear_selection": "🗑️ Effacer la sélection",
        "doctrine_report.column_target_pct": "Objectif %",
        "doctrine_report.column_target": "Cible",
        "doctrine_report.column_target_help": "Nombre de fits requis en stock.",
        "doctrine_report.column_daily_sales": "Ventes quotidiennes",
        "doctrine_report.column_daily_sales_help": "Ventes moyennes sur les 30 derniers jours.",
        "doctrine_report.column_group_help": "Groupe du vaisseau.",
        "doctrine_report.column_ship": "Vaisseau",
        "doctrine_report.column_ship_help": "Nom du vaisseau.",
        "doctrine_report.column_ship_id_help": "ID du type de vaisseau.",
        "doctrine_report.column_fit_id": "ID Fit",
        "doctrine_report.column_fit_id_help": "ID du fit de doctrine.",
        "doctrine_report.column_price_help": "Prix du vaisseau.",
        "doctrine_report.column_total_cost": "Coût total",
        "doctrine_report.column_total_cost_help": "Coût total du fit.",
        "common.market_hub": "Hub de marche",
        "common.select": "Sélection",
        "common.item": "Objet",
        "common.category": "Catégorie",
        "common.group": "Groupe",
        "common.price": "Prix",
        "low_stock.title": "Outil Stock Faible {market_name}",
        "low_stock.description": (
            "Cette page montre les objets bientot en rupture. **Days Remaining** indique "
            "combien de jours les ventes peuvent etre soutenues avec le stock actuel. "
            "**Used In Fits** montre les doctrines utilisant l'objet et le nombre de fits possibles."
        ),
        "low_stock.filters_header": "Filtres",
        "low_stock.filters_help": "Utilisez les filtrés ci-dessous pour personnaliser la vue.",
        "low_stock.item_type_filters": "Filtres de type",
        "low_stock.doctrine_only": "Objets de doctrine uniquement",
        "low_stock.doctrine_only_help": "Afficher seulement les objets utilises dans une doctrine.",
        "low_stock.tech2_only": "Objets Tech II uniquement",
        "low_stock.tech2_only_help": "Afficher seulement les objets Tech II (metaGroupID=2).",
        "low_stock.faction_only": "Objets faction uniquement",
        "low_stock.faction_only_help": "Afficher seulement les objets faction (metaGroupID=4).",
        "low_stock.category_filter": "Filtre de catégorie",
        "low_stock.select_categories": "Sélectionner des catégories",
        "low_stock.select_categories_help": "Sélectionnez une ou plusieurs catégories.",
        "low_stock.doctrine_fit_filter": "Filtre doctrine/fit",
        "low_stock.select_doctrine": "Sélectionner une doctrine",
        "low_stock.select_doctrine_help": "N'afficher que les objets d'une doctrine spécifique.",
        "low_stock.select_fit": "Sélectionner un fit",
        "low_stock.select_fit_help": "N'afficher que les objets d'un fit spécifique.",
        "low_stock.days_filter": "Filtre jours restants",
        "low_stock.max_days_remaining": "Jours restants maximum",
        "low_stock.max_days_remaining_help": "Afficher seulement les objets au-dessous de cette limite.",
        "low_stock.metric_critical": "Objets critiques (≤3 jours)",
        "low_stock.metric_low": "Objets faibles (3-7 jours)",
        "low_stock.metric_total": "Total filtrés",
        "low_stock.subheader_fit": "Stock faible : {ship_name}",
        "low_stock.subheader_doctrine": "Stock faible : {doctrine_name}",
        "low_stock.subheader_all": "Objets à stock faible",
        "low_stock.column_select_help": "Cochez les objets a inclure dans l'export CSV.",
        "low_stock.column_item_help": "Nom de l'objet.",
        "low_stock.column_volume_remaining": "Restant",
        "low_stock.column_volume_remaining_help": "Quantite totale actuellement disponible.",
        "low_stock.column_fits": "Fits",
        "low_stock.column_fits_help": "Nombre total de fits possibles avec ce stock.",
        "low_stock.column_days": "Jours",
        "low_stock.column_days_help": "Jours de stock restants selon la moyenne historique.",
        "low_stock.column_avg_vol": "Vol. moy.",
        "low_stock.column_avg_vol_help": "Volume quotidien moyen sur les 30 derniers jours.",
        "low_stock.column_used_in_fits": "Utilise dans les fits",
        "low_stock.column_used_in_fits_help": "Vaisseaux de doctrine utilisant cet objet.",
        "low_stock.column_category_help": "Catégorie de l'objet.",
        "low_stock.column_group_help": "Groupe de l'objet.",
        "low_stock.export_header": "Exporter les objets sélectionnés",
        "low_stock.reset_selections": "Réinitialiser la sélection",
        "low_stock.reset_selections_help": "Effacer toutes les lignes cochées et l'export ci-dessous.",
        "low_stock.export_no_selection": "Sélectionnez une ou plusieurs lignes pour activer l'export.",
        "low_stock.export_qty_caption": (
            "Les quantités réapprovisionnent chaque objet à {days} jours de stock "
            "(volume quotidien moyen × {days} − stock actuel)."
        ),
        "low_stock.chart_section": "Jours restants par objet",
        "low_stock.chart_title": "Jours de stock restants",
        "low_stock.chart_days_label": "Jours restants",
        "low_stock.chart_critical_level": "Niveau critique (3 jours)",
        "builder_helper.title": "Aide Builder",
        "builder_helper.description": (
            "Analyse des coûts de fabrication par rapport aux prix du marché pour une liste d'objets fixe. "
            "Les coûts de fabrication proviennent du catalogue de coûts synchronisé localement. "
            "ISK/Heure = (Vente Marché − Coûts de fabrication) ÷ Temps de fabrication × 3600."
        ),
        "import_helper.title": "Aide Import {market_name}",
        "import_helper.description": (
            "Trouvez les objets dont le prix local dépasse nettement le prix de vente Jita. "
            "Le profit 30J utilise `(Prix local - Vente Jita) * Volume moyen quotidien * 30`, le RRP utilise "
            "`Vente Jita * (1 + marge)`."
        ),
        "import_helper.caption_green": "Vert",
        "import_helper.caption_grey": "Gris",
        "import_helper.caption_estimated_price": (
            "Les cellules {color_label} indiquent des prix locaux estimes a 140 % "
            "de la vente Jita (aucun ordre de vente local)"
        ),
        "import_helper.caption_floored_volume": (
            "Les cellules {color_label} indiquent un volume 30J force a 0.5 "
            "(historique insuffisant)"
        ),
        "import_helper.filters_header": "Filtres",
        "import_helper.categories": "Catégories",
        "import_helper.categories_help": "Limiter le tableau a une ou plusieurs catégories.",
        "import_helper.search_items": "Rechercher des objets",
        "import_helper.search_items_help": "Filtre par nom sans tenir compte de la casse.",
        "import_helper.profitable_only": "Profit positif uniquement",
        "import_helper.profitable_only_help": "Masquer les objets dont le prix local n'est pas supérieur a Jita.",
        "import_helper.min_capital_utilis": "Capital Utilis minimum",
        "import_helper.min_capital_utilis_help": "0,10 signifie au moins 10 % apres expédition.",
        "import_helper.min_turnover_30d": "CA minimum sur 30J",
        "import_helper.min_turnover_30d_help": "Masquer les objets sous ce chiffre d'affaires 30J.",
        "import_helper.shipping_cost_per_m3": "Coût d'expédition par m3",
        "import_helper.shipping_cost_per_m3_help": (
            "Utilise pour calculer l'expédition. La valeur par défaut vient de settings.toml."
        ),
        "import_helper.markup_margin": "Marge",
        "import_helper.markup_margin_help": "Utilisee pour le RRP. 0,20 signifie 20 % au-dessus de Jita.",
        "import_helper.metric_total_items": "Total objets",
        "import_helper.metric_profitable_items": "Objets profitables",
        "import_helper.metric_avg_capital_utilis": "Capital Utilis moyen",
        "import_helper.column_item_help": "Nom localisé si disponible.",
        "import_helper.column_rrp_help": "Prix conseillé base sur Jita et la marge.",
        "import_helper.column_jita_sell_help": "Prix de vente Jita.",
        "import_helper.column_jita_buy_help": "Prix d'achat Jita.",
        "import_helper.column_shipping_help": (
            "Calcule comme volume m3 multiplié par {shipping_cost_per_m3}."
        ),
        "import_helper.column_profit_30d_help": "Calcule a partir du profit unitaire et du volume moyen sur 30 jours.",
        "import_helper.column_turnover_30d_help": "Unités vendues sur 30 jours multipliées par le prix Jita.",
        "import_helper.column_volume_30d_help": "Volume moyen quotidien multiplié par 30.",
        "import_helper.column_capital_utilis_help": "Efficacité du capital apres expédition.",
        "import_helper.column_rrp": "RRP",
        "import_helper.column_jita_sell": "Vente Jita",
        "import_helper.column_jita_buy": "Achat Jita",
        "import_helper.column_shipping": "Expédition",
        "import_helper.column_profit_30d": "Profit 30J",
        "import_helper.column_turnover_30d": "CA 30J",
        "import_helper.column_volume_30d": "Volume 30J",
        "import_helper.column_capital_utilis": "Capital Utilis",
        "builder_helper.filters_header": "Filtres",
        "builder_helper.categories": "Catégories",
        "builder_helper.categories_help": "Limiter le tableau à une ou plusieurs catégories d'articles.",
        "builder_helper.search_items": "Rechercher des articles",
        "builder_helper.search_items_help": "Filtre par nom sans tenir compte de la casse.",
        "builder_helper.loading": "Chargement des données du Builder…",
        "builder_helper.error_loading_data": "Impossible de charger les données du Builder. Vérifiez la base locale et essayez de rafraîchir.",
        "builder_helper.no_data": "Aucune donnée de générateur disponible.",
        "builder_helper.price_basis_label": "Rentabilité basée sur",
        "builder_helper.price_basis_avg": "Prix moyen 30 jours",
        "builder_helper.price_basis_current": "Prix actuel",
        "builder_helper.metric_items": "Articles",
        "builder_helper.metric_with_build_cost": "Avec coût de fabrication",
        "builder_helper.metric_profitable": "Rentable (vs vente locale)",
        "builder_helper.column_item_name": "Nom de l'article",
        "builder_helper.column_item_name_help": "Nom du type d'article.",
        "builder_helper.column_category": "Catégorie",
        "builder_helper.column_category_help": "Catégorie d'article.",
        "builder_helper.column_group": "Groupe",
        "builder_helper.column_group_help": "Groupe d'article.",
        "builder_helper.column_market_sell_price": "Vente Marché",
        "builder_helper.column_market_sell_price_help": "Prix de vente le plus bas sur le marché local (4-HWWF). Revient à Jita × 1,4 s'il n'y a pas de commandes de vente locales.",
        "builder_helper.column_jita_sell_price": "Vente Jita",
        "builder_helper.column_jita_sell_price_help": "Prix de vente Jita (Fuzzwork).",
        "builder_helper.column_build_cost": "Coût de fabrication",
        "builder_helper.column_build_cost_help": "Coût de fabrication total par unité depuis le catalogue synchronisé (ME10/TE10, Sotiyo, Null-sec).",
        "builder_helper.column_cap_utils": "Capital Utilis",
        "builder_helper.column_cap_utils_help": "(Vente Marché − Coût de fabrication) ÷ Coût de fabrication",
        "builder_helper.column_isk_per_hour": "ISK/Heure",
        "builder_helper.column_isk_per_hour_help": "(Vente Marché − Coûts de fabrication) ÷ Temps de fabrication × 3600.",
        "builder_helper.column_profit_30d": "Profit 30J",
        "builder_helper.column_profit_30d_help": "(Vente Marché − Coût de fabrication) × Volume 30J",
        "builder_helper.column_turnover_30d": "CA 30J",
        "builder_helper.column_turnover_30d_help": "Vente Jita × Volume 30J",
        "builder_helper.column_volume_30d": "Volume 30J",
        "builder_helper.column_volume_30d_help": "Volume commercial total des 30 derniers jours.",
        "builder_helper.footer": "Les coûts de fabrication proviennent du catalogue synchronisé — Sotiyo / Null-sec / bonus coût système −50% / indice fabrication 3% / sans frais d'installation. ME et cycles varient selon le niveau (T1 : ME10 / 10 cycles ; T2 modules/drones/munitions : ME0–4 / 5–10 cycles ; T2 vaisseaux : ME3 / 3 cycles). La vente marché revient à Jita × 1,4 s'il n'y a pas de commandes de vente locales.",
        "pricer.title": "Estimateur Winter Coalition",
        "pricer.description": "Estimez objets et fittings avec les données de marché Jita et {market_name}.",
        "pricer.input_section": "Saisie",
        "pricer.input_placeholder": (
            "Collez les objets ici dans l'un de ces formats :\n\n"
            "Fitting EFT :\n"
            "[Hurricane, PVP Fit]\n"
            "Damage Control II\n"
            "1600mm Steel Plates II\n"
            "...\n\n"
            "Tabulation (objet en premier) :\n"
            "Tritanium\t10000\n"
            "Pyerite\t5000\n\n"
            "Tabulation (quantité en premier) :\n"
            "10000\tTritanium\n"
            "5000\tPyerite"
        ),
        "pricer.input_label": "Collez un fitting EFT ou une liste d'objets :",
        "pricer.price_items": "Estimer",
        "pricer.fetching_prices": "Récupération des prix...",
        "pricer.format_label": "Format",
        "pricer.format_multibuy": "Multibuy/Liste d'objets",
        "pricer.totals": "Totaux",
        "pricer.column_icon": "Icône",
        "pricer.column_icon_help": "Icône de l'objet.",
        "pricer.column_type_id_help": "ID de type.",
        "pricer.column_item_help": "Nom de l'objet.",
        "pricer.column_qty": "Qté",
        "pricer.column_qty_help": "Quantité.",
        "pricer.column_slot": "Slot",
        "pricer.column_slot_help": "Type de slot.",
        "pricer.column_local_sell": "Vente {market_name}",
        "pricer.column_local_sell_help": "Prix de vente minimum par unité sur {market_name}.",
        "pricer.column_local_sell_volume": "Vol {market_name}",
        "pricer.column_local_sell_volume_help": "Volume de vente sur {market_name}.",
        "pricer.column_jita_sell": "Vente Jita",
        "pricer.column_jita_sell_help": "Prix de vente Jita par unité.",
        "pricer.column_jita_buy": "Achat Jita",
        "pricer.column_jita_buy_help": "Prix d'achat Jita par unité.",
        "pricer.column_jita_sell_total": "Total vente Jita",
        "pricer.column_jita_sell_total_help": "Valeur totale en vente Jita.",
        "pricer.column_jita_buy_total": "Total achat Jita",
        "pricer.column_jita_buy_total_help": "Valeur totale en achat Jita.",
        "pricer.column_local_buy": "Achat {market_name}",
        "pricer.column_local_buy_help": "Prix d'achat maximum par unité sur {market_name}.",
        "pricer.column_local_sell_total": "Total vente {market_name}",
        "pricer.column_local_sell_total_help": "Valeur totale en vente sur {market_name}.",
        "pricer.column_local_buy_total": "Total achat {market_name}",
        "pricer.column_local_buy_total_help": "Valeur totale en achat sur {market_name}.",
        "pricer.column_volume": "Vol (m³)",
        "pricer.column_volume_help": "Volume par unité en m³.",
        "pricer.column_total_volume": "Vol total (m³)",
        "pricer.column_total_volume_help": "Volume total (Qté × Volume).",
        "pricer.column_category_help": "Catégorie de l'objet.",
        "pricer.column_avg_daily_volume": "Moy/Jour",
        "pricer.column_avg_daily_volume_help": "Volume moyen quotidien (30 jours).",
        "pricer.column_days_of_stock": "Jours de stock",
        "pricer.column_days_of_stock_help": "Jours de stock restants selon les ventes moyennes.",
        "pricer.column_is_doctrine_help": "Objet utilisé dans des fittings de doctrine.",
        "pricer.column_doctrine_ships_help": "Vaisseaux de doctrine qui utilisent cet objet.",
        "pricer.metric_local_sell_help": "Valeur totale aux prix de vente {market_name}.",
        "pricer.metric_local_buy_help": "Valeur totale aux prix d'achat {market_name}.",
        "pricer.metric_jita_sell_help": "Valeur totale aux prix de vente Jita.",
        "pricer.metric_jita_buy_help": "Valeur totale aux prix d'achat Jita.",
        "pricer.total_volume_label": "Volume total",
        "pricer.items": "Objets",
        "pricer.display": "Affichage",
        "pricer.display_item_prices": "prix unitaires",
        "pricer.display_total_prices": "prix totaux",
        "pricer.display_help": "Basculer entre prix unitaires et totaux.",
        "pricer.show_jita_prices": "Afficher les prix Jita",
        "pricer.show_stock_metrics": "Afficher les indicateurs de stock",
        "pricer.show_stock_metrics_help": "Afficher le volume moyen quotidien et les jours de stock.",
        "pricer.highlight_doctrine_items": "Surligner les objets de doctrine",
        "pricer.highlight_doctrine_items_help": "Surligner les objets utilisés dans des fittings de doctrine.",
        "pricer.show_targets": "Afficher les objectifs de doctrine",
        "pricer.show_targets_help": "Afficher l'objectif de doctrine de chaque objet et le stock local en pourcentage de cet objectif.",
        "pricer.column_target": "Objectif",
        "pricer.column_target_help": "Objectif de doctrine pour cet objet : MAX(quantité par fitting × objectif du fitting) parmi les fittings qui l'utilisent. Vide si aucun fitting de doctrine de ce marché n'utilise l'objet.",
        "pricer.column_pct_of_target": "% de l'objectif",
        "pricer.column_pct_of_target_help": "Stock local en pourcentage de l'objectif de doctrine.",
        "pricer.filter.label": "Filtres",
        "pricer.filter.below_target": "Sous l'objectif",
        "pricer.filter.above_jita": "Au-dessus de {pct} % du prix Jita",
        "pricer.filter.no_matches": "Aucun objet ne correspond aux filtres sélectionnés.",
        "pricer.targets_unavailable": "Impossible de charger les objectifs de doctrine. Les colonnes d'objectif et le filtre « Sous l'objectif » sont masqués.",
        "pricer.issues": "Problèmes",
        "pricer.unpriced_items": "⚠️ {count} objets n'ont pas pu être estimés",
        # Janice-style appraisal card layout
        "pricer.appraisal.title": "Estimation - {fit_name} @ {market_name}",
        "pricer.appraisal.title_empty": "Nouvelle estimation — collez un fit EFT ou une liste d'objets",
        "pricer.appraisal.label_created": "Créée",
        "pricer.appraisal.label_priced_at": "Estimé sur",
        "pricer.appraisal.label_volume": "Volume",
        "pricer.appraisal.label_buy": "Achat",
        "pricer.appraisal.label_split": "Mixte",
        "pricer.appraisal.label_sell": "Vente",
        "pricer.appraisal.fit_name_default": "Multibuy",
        "pricer.appraisal.action_download": "📥 Télécharger CSV",
        "pricer.appraisal.action_reset": "🔄 Réinitialiser",
        # Fit Availability
        "pricer.fits.section_header": "Disponibilité du fit",
        "pricer.fits.headline_unit": "fits disponibles",
        "pricer.fits.headline_zero_label": "Aucun fit disponible avec le stock actuel",
        "pricer.fits.metric_items_in_fit": "Objets dans le fit",
        "pricer.fits.metric_bottleneck": "Objets bloquants",
        "pricer.fits.metric_total_isk": "Coût total @ vente locale",
        "pricer.fits.toggle_equivalents": "Utiliser les équivalents factions",
        "pricer.fits.toggle_equivalents_help": (
            "Agréger le stock entre modules factions équivalents (p. ex. toutes les variantes Heavy Pulse Laser II)."
        ),
        "pricer.fits.equivalents_unavailable": (
            "Recherche d'équivalents indisponible ; utilisation du stock brut."
        ),
        "pricer.fits.bottleneck_caption": (
            "Goulot : {name} — disponible {stock}, requis {required} par fit."
        ),
        "pricer.fits.callout_zero": "Aucun fit disponible. Objets limitants :",
        "pricer.fits.callout_low": "Seulement {count} fits disponibles. Objets limitants :",
        "pricer.fits.callout_more": "+{count} de plus",
        "pricer.fits.column_required": "Par fit",
        "pricer.fits.column_in_stock": "En stock",
        "pricer.fits.column_fits_possible": "Fits",
        "pricer.fits.column_status": "Statut",
        "pricer.fits.column_equivalents": "🔄",
        "pricer.fits.column_equivalents_help": "Le stock inclut les modules factions équivalents.",
        "pricer.fits.total_isk_partial": "(partiel : {count} objet sans prix)",
        "pricer.fits.total_isk_partial_plural": "(partiel : {count} objets sans prix)",
        "pricer.fits.stock_unknown_warning": (
            "{count} objet a un stock inconnu (pas de données de marché locales) ; les fits disponibles peuvent être sous-estimés."
        ),
        "pricer.fits.stock_unknown_warning_plural": (
            "{count} objets ont un stock inconnu (pas de données de marché locales) ; les fits disponibles peuvent être sous-estimés."
        ),
        "pricer.jita_provider_failed": (
            "Prix Jita indisponibles pour {count} objet(s) ; leurs colonnes Jita affichent 0."
        ),
        "pricer.error_processing": (
            "Échec de l'estimation. Vérifiez le format d'entrée et réessayez ; "
            "les détails sont dans le journal de l'application."
        ),
        "build_costs.title": "Outil de Coût de Production",
        "build_costs.category_label": "Sélectionner une catégorie",
        "build_costs.category_placeholder": "Vaisseau",
        "build_costs.category_help": "Sélectionnez une catégorie pour filtrer les groupes et les objets.",
        "build_costs.group_label": "Sélectionner un groupe",
        "build_costs.item_label": "Sélectionner un objet",
        "build_costs.runs_label": "Cycles",
        "build_costs.me_label": "ME",
        "build_costs.te_label": "TE",
        "build_costs.material_price_source_label": "Sélectionner une source de prix des matériaux",
        "build_costs.material_price_source_help": (
            "Source des prix matériaux utilisee pour le calcul. ESI Average est le prix moyen CCP "
            "de la fenetre industrielle, Jita Sell est le prix de vente minimum a Jita, et Jita "
            "Buy est le prix d'achat maximum a Jita."
        ),
        "build_costs.price_source_esi_average": "Moyenne ESI",
        "build_costs.price_source_jita_sell": "Vente Jita",
        "build_costs.price_source_jita_buy": "Achat Jita",
        "market_stats.mineral_price_comparison": "Comparaison des prix des mineraux",
        "market_stats.isotope_and_fuel_block_comparison": "Isotopes et blocs de carburant",
        "market_stats.pill_filter_label": "Filtre de catégorie",
        "market_stats.pill_all": "Tous",
        "market_stats.pill_ships": "Vaisseaux",
        "market_stats.pill_doctrine_ships": "Vaisseaux de doctrine",
        "market_stats.pill_modules": "Modules",
        "market_stats.pill_materials": "Matériaux",
        "build_costs.show_closed_structures_label": "Afficher les structures fermées",
        "build_costs.show_closed_structures_help": "Afficher les structures non ouvertes au public.",
        "build_costs.recalculate_for_structure": "Recalculez pour voir les coûts de {structure}.",
        "build_costs.structure_compare_label": "Structures",
        "build_costs.structure_compare_placeholder": "Toutes les structures",
        "build_costs.structure_compare_help": (
            "Choisissez une structure pour comparer les couts de production. Laissez vide pour "
            "afficher toutes les structures."
        ),
        "build_costs.parameters_changed": (
            "⚠️ Les parametres ont change. Cliquez sur 'Recalculer' pour mettre a jour les résultats."
        ),
        "build_costs.calculate": "Calculer",
        "build_costs.recalculate": "Recalculer",
        "build_costs.calculate_help": "Cliquez pour calculer le coût de l'objet sélectionné.",
        "build_costs.industry_indexes_last_updated": "Indices industriels mis à jour le : {timestamp}",
        "build_costs.progress_start": "Récupération des données de {total} structures...",
        "build_costs.progress_fetching": "Récupération {current} sur {total} structures : {structure}",
        "build_costs.no_results": (
            "Aucun résultat retourne. Il s'agit probablement d'un probleme avec l'API industrielle "
            "externe. Réessayez plus tard."
        ),
        "build_costs.header": "Coût de production pour {item_name}",
        "build_costs.summary": (
            "Coût de production pour {item_name} avec {runs} cycles, {me} ME, {te} TE et "
            "{price_source} comme source de prix des matériaux (type_id : {type_id})"
        ),
        "build_costs.metric_build_cost_per_unit": "Coût de production par unite",
        "build_costs.metric_build_cost_per_unit_help": "Base sur la structure la moins chère : {structure}",
        "build_costs.metric_total_build_cost": "Coût total de production",
        "build_costs.materials_job_cost": "**Matériaux :** {materials} ISK | **Cout job :** {job_cost} ISK",
        "build_costs.market_price_summary": (
            "**Prix {market_name} :** <span style='color: orange;'>{price} ISK</span> "
            "(profit : {profit} ISK | {margin}%)"
        ),
        "build_costs.no_market_price": "Aucune donnée de prix {market_name} pour cet objet",
        "build_costs.jita_price_summary": (
            "**Prix Jita :** <span style='color: orange;'>{price} ISK</span> "
            "(profit : {profit} ISK | {margin}%)"
        ),
        "build_costs.no_jita_price": "Aucune donnée de prix Jita pour cet objet",
        "build_costs.super_note": (
            '<span style="font-weight: bold;">Note :</span> '
            '<span style="color: orange;">Seules les structures configurees pour la construction '
            "de supercapitaux sont affichees.</span>"
        ),
        "build_costs.material_breakdown": "Détail des matériaux",
        "build_costs.material_breakdown_for_structure": "Détail des matériaux : {structure}",
        "build_costs.material_breakdown_selector": "Sélectionner une structure pour voir le detail des matériaux",
        "build_costs.material_breakdown_selector_help": (
            "Choisissez une structure pour afficher les quantites et couts detailles des matériaux."
        ),
        "build_costs.material_breakdown_missing": "Aucune donnee trouvée pour la structure : {structure}",
        "build_costs.material_breakdown_summary": (
            "Cout matériaux de {item} : <span style='color: orange;'>**{cost} ISK**</span> "
            "(*{volume} m3*) - {price_source}"
        ),
        "build_costs.material_breakdown_tip": (
            "💡 **Astuce :** Vous pouvez télécharger ces données en CSV via l'icone de telechargement "
            "(⬇️) en haut à droite du tableau."
        ),
        "build_costs.selected_structure": "Structure sélectionnée",
        "build_costs.empty_subheader": "Outil de Coût de Production WC Markets",
        "build_costs.empty_description": (
            "Sélectionnez une catégorie, un groupe et un objet dans la barre latérale pour calculer "
            "le coût de production. Les résultats sont calcules pour toutes les structures de la base "
            "et triés par cout total. Vous pouvez aussi comparer avec une structure precise et afficher "
            "le detail des matériaux."
        ),
        "build_costs.tool_description": """
    - <span style="font-weight: bold; color: orange;">Cycles :</span> Nombre de cycles a calculer.
    - <span style="font-weight: bold; color: orange;">ME :</span> Efficacite materielle du blueprint. (par defaut 0)
    - <span style="font-weight: bold; color: orange;">TE :</span> Efficacite temporelle du blueprint. (par defaut 0)
    - <span style="font-weight: bold; color: orange;">Source de prix des materiaux :</span> Source de prix utilisee pour les calculs.
        - *Moyenne ESI* - prix moyen CCP de la fenetre industrielle.
        - *Vente Jita* - prix de vente minimum a Jita.
        - *Achat Jita* - prix d'achat maximum a Jita.
    - <span style="font-weight: bold; color: orange;">Structure :</span> Structure de comparaison des couts. (optionnel)
    - <span style="font-weight: bold; color: orange;">Competences :</span> Toutes les competences sont supposees au niveau 5.
    """,
        "build_costs.no_buildable_items": (
            "Aucun objet constructible trouvé pour le groupe {group_name}. Cela peut indiquer "
            "qu'une table SDE comme `industryActivityProducts` manque. Essayez une synchronisation "
            "ou choisissez un autre groupe."
        ),
        "build_costs.load_items_error": "Impossible de charger les objets du groupe : {error}",
        "build_costs.invalid_selected_item": "L'objet sélectionné {item_name} n'est pas constructible",
        "build_costs.item_not_found": "L'objet sélectionné {item_name} est introuvable dans la base de types",
        "build_costs.invalid_item": "Objet invalide : {error}",
        "build_costs.select_valid_item": (
            "L'objet sélectionné {item_name} n'est pas constructible. Veuillez choisir un objet "
            "valide dans la barre latérale."
        ),
        "build_costs.unknown_type": "Inconnu ({type_id})",
        "build_costs.special_group_sovereignty_hub": "Hub de souverainete",
        "build_costs.column_structure": "Structure",
        "build_costs.column_structure_help": "Nom de la structure.",
        "build_costs.column_structure_type": "Type",
        "build_costs.column_units": "Unités",
        "build_costs.column_units_help": "Nombre d'unités produites.",
        "build_costs.column_total_cost": "Coût total",
        "build_costs.column_total_cost_help": "Coût total pour produire ces unités.",
        "build_costs.column_cost_per_unit": "Cout par unite",
        "build_costs.column_cost_per_unit_help": "Coût de production par unite.",
        "build_costs.column_material_cost": "Cout matériaux",
        "build_costs.column_material_cost_help": "Coût total des matériaux.",
        "build_costs.column_total_job_cost": "Coût total du job",
        "build_costs.column_total_job_cost_help": (
            "Coût total du job incluant taxe d'installation, surcharge SCC et indice système."
        ),
        "build_costs.column_facility_tax": "Taxe d'installation",
        "build_costs.column_facility_tax_help": "Coût de la taxe d'installation.",
        "build_costs.column_scc_surcharge": "Surcharge SCC",
        "build_costs.column_scc_surcharge_help": "Coût de la surcharge SCC.",
        "build_costs.column_system_cost_index": "Indice de cout",
        "build_costs.column_rigs": "Rigs",
        "build_costs.column_rigs_help": "Rigs installés sur la structure.",
        "build_costs.column_comparison_cost": "Coût de comparaison",
        "build_costs.column_comparison_cost_help": "Difference avec le cout total de la structure sélectionnée.",
        "build_costs.column_comparison_cost_per_unit": "Coût de comparaison par unite",
        "build_costs.column_comparison_cost_per_unit_help": (
            "Difference avec le cout par unite de la structure sélectionnée."
        ),
        "build_costs.column_material_help": "Nom du matériau requis.",
        "build_costs.column_quantity": "Quantite",
        "build_costs.column_quantity_help": "Quantite de matériau nécessaire.",
        "build_costs.column_volume_per_unit": "Volume/unite",
        "build_costs.column_volume_per_unit_help": "Volume par unite de matériau (m3).",
        "build_costs.column_total_volume": "Volume total",
        "build_costs.column_total_volume_help": "Volume total de ce matériau (m3).",
        "build_costs.column_unit_price": "Prix unitaire",
        "build_costs.column_unit_price_help": "Cout par unite de matériau (ISK).",
        "build_costs.column_total_cost_materials_help": "Coût total pour ce matériau (ISK).",
        "build_costs.column_percent_total": "% du total",
        "build_costs.column_percent_total_help": "Pourcentage du cout total des matériaux.",
        "build_costs.data_source_description": (
            "Les coûts de construction enregistrés sont chargés directement depuis la base de données du marché. "
            "Utilisez la barre latérale pour filtrer les lignes mises en cache par catégorie, groupe et article."
        ),
        "build_costs.quantity_label": "Quantité",
        "build_costs.quantity_help": "Multiplicateur appliqué au coût de construction par unité enregistré.",
        "build_costs.no_cost_data": (
            "Aucune ligne de coût de construction enregistrée n'a été trouvée dans cette base de données du marché. "
            "Exécutez la collecte backend des coûts de construction et synchronisez la base de données du marché, puis rechargez cette page."
        ),
        "build_costs.no_cost_data_for_item": (
            "Aucune ligne de coût de construction enregistrée n'a été trouvée pour le type_id {type_id}."
        ),
        "build_costs.db_summary": (
            "Données de construction enregistrées pour {item_name}. Quantité : {quantity}, ME en cache : {me}, "
            "runs en cache : {runs}, type_id : {type_id}."
        ),
        "build_costs.metric_build_time_per_unit": "Temps de construction / unité",
        "build_costs.metric_total_build_time": "Temps total de construction",
        "build_costs.cost_updated": "Dernière mise à jour du coût enregistré : {fetched_at}",
        "build_costs.detail_header": "Coût de construction enregistré",
        "build_costs.group_catalog_header": "Coûts de construction enregistrés dans {group_name}",
        "build_costs.not_available": "N/D",
        "build_costs.column_build_time_per_unit": "Temps / unité",
        "build_costs.column_total_build_time": "Temps total",
        "build_costs.column_cached_me": "ME en cache",
        "build_costs.column_cached_runs": "Runs en cache",
        "build_costs.column_fetched_at": "Récupéré le",
    },
    "ru": {
        "pricer.stock.status": "Состояние запаса",
        "pricer.stock.critical": "Критически мало",
        "pricer.stock.understocked": "Недостаточный запас",
        "pricer.stock.healthy": "Норма",
        "market_stats.thirty_day_market_stats": "Статистика рынка за 30 дней (нажмите, чтобы свернуть)",
        "app.page_title": "Рынки WinterCo",
        "app.language_label": "Язык",
        "nav.section.market_stats": "Статистика рынка",
        "nav.section.analysis_tools": "Инструменты анализа",
        "nav.section.data": "Данные",
        "nav.page.market_stats": "📈Статистика",
        "nav.page.low_stock": "⚠️Низкие запасы",
        "nav.page.import_helper": "📦Помощник импорта",
        "nav.page.builder_helper": "🔨Builder Helper",
        "nav.page.doctrine_status": "⚔️Статус доктрины",
        "nav.page.doctrine_report": "📝Отчёт доктрины",
        "nav.page.build_costs": "🏗️Стоимость производства",
        "nav.page.pricer": "🏷️Оценка",
        "nav.page.downloads": "📥Загрузки",
        "nav.page.market_dashboard": "📊 Панель",
        "dashboard.title": "Панель рынка {market_name}",
        "dashboard.market_overview": "Обзор рынка",
        "dashboard.commodity_tables": "Таблицы товаров",
        "dashboard.market_activity": "Активность рынка",
        "dashboard.kpi_total_market_value": "Общая стоимость рынка",
        "dashboard.kpi_active_sell_orders": "Активные ордера продажи",
        "dashboard.kpi_active_buy_orders": "Активные ордера покупки",
        "dashboard.kpi_items_listed": "Товаров на рынке",
        "dashboard.kpi_last_updated": "Последнее обновление",
        "dashboard.doctrine_ships": "Корабли доктрины \u2014 Запас vs Цель",
        "dashboard.popular_modules": "Популярные модули \u2014 Спрос и цены",
        "dashboard.column_target": "Цель",
        "dashboard.column_ship_hulls": "Корпуса",
        "dashboard.column_fits_available": "Фитов",
        "dashboard.column_status": "Статус",
        "dashboard.column_target_pct": "% цели фитов",
        "dashboard.column_qty_needed": "Нужно",
        "dashboard.column_fits": "Фиты",
        "dashboard.doctrine_modules": "Модули доктрин \u2014 Запас и цели",
        "dashboard.filter_label": "Фильтр",
        "dashboard.filter_low_stock": "Мало в наличии",
        "dashboard.filter_all": "Все",
        "dashboard.filter_showing": "Показывается:",
        "dashboard.shortcut_key": "Кнопки в строке: {market_icon} открывает {market_stats} · {doctrine_icon} открывает {doctrine_status}",
        "doctrine_status.module_filter_banner": "Показаны фиты, использующие **{module_name}** ({fit_count} фитов)",
        "nav.back_to_dashboard": "← Панель",
        "doctrine_status.ship_filter_banner": "Показаны **{ship_name}** ({fit_count} фитов)",
        "doctrine_status.show_all_fits": "✕ Показать все фиты",
        "doctrine_status.module_filter_unavailable": "Информация о фитах для модуля с ID {module_id} недоступна. Фильтр по модулю не может быть применён.",
        "doctrine_status.title": "Статус доктрины {market_name}",
        "doctrine_status.tab_market_stock": "Рыночный запас",
        "doctrine_status.tab_fit_details": "Детали фита",
        "doctrine_status.show_fit_details": "Показать детали фита",
        "doctrine_status.low_stock_modules": "Модули с низким запасом",
        "doctrine_status.no_fits": "В базе данных не найдены фиты доктрины.",
        "doctrine_status.selected_items_help": (
            "Нажмите значок копирования, чтобы скопировать выбранные предметы в буфер обмена "
            "в формате Eve Multibuy/JEve Assets stockpiles."
        ),
        "doctrine_report.subtitle": "Статус рынка {market_name} по доктринам",
        "doctrine_report.no_data": "Нет данных для отображения",
        "doctrine_report.metric_total_fits": "Всего доступных фитов",
        "doctrine_report.metric_total_hulls": "Всего корпусов",
        "doctrine_report.metric_avg_target_pct": "Средний target %",
        "doctrine_report.role_dps": "💥 **DPS** — Основные DPS корабли",
        "doctrine_report.role_logi": "🏥 **Logi** — Логистические корабли",
        "doctrine_report.role_links": "📡 **Links** — Командные корабли",
        "doctrine_report.role_support": "🛠️ **Support** — EWAR, tackle и другая поддержка",
        "doctrine_report.stock_status": "Статус запаса",
        "doctrine_report.stock_status_summary": (
            "*Сводка по статусу трёх модулей с самым низким запасом для каждого корабля в выбранной "
            "доктрине. Числа в скобках показывают, сколько фитов поддерживает текущий запас. "
            "Используйте флажки для выбора элементов для CSV.*"
        ),
        "doctrine_report.fit_id": "Fit ID",
        "doctrine_report.target": "Target",
        "doctrine_report.no_target_found": "Для этого фита target не найден",
        "doctrine_report.equivalent_stock_caption": "🔄 Запас включает эквивалентные модули",
        "doctrine_report.no_fits": "В базе данных не найдены фиты доктрины.",
        "doctrine_report.select_doctrine": "Выберите доктрину",
        "doctrine_report.target_multiplier": "Множитель target",
        "doctrine_report.target_multiplier_help": (
            "Этот множитель применяется к target для каждого фита, чтобы сделать его более или менее агрессивным. "
            "Значение по умолчанию 1.0."
        ),
        "doctrine_report.current_target_multiplier": "Текущий множитель target: {value}",
        "doctrine_report.ship_image_not_available": "🚀 Изображение корабля недоступно",
        "doctrine_report.doctrine_id": "Doctrine ID: {doctrine_id}",
        "doctrine_report.selected_items": "Выбранные предметы",
        "doctrine_report.modules_label": "Модули:",
        "doctrine_report.no_items_selected": "Нет выбранных предметов",
        "doctrine_report.export_options": "Параметры экспорта",
        "doctrine_report.download_csv": "📥 Скачать CSV",
        "doctrine_report.clear_selection": "🗑️ Очистить выбор",
        "doctrine_report.column_target_pct": "Target %",
        "doctrine_report.column_target": "Target",
        "doctrine_report.column_target_help": "Количество фитов, необходимых в stock.",
        "doctrine_report.column_daily_sales": "Дневные продажи",
        "doctrine_report.column_daily_sales_help": "Средние дневные продажи за последние 30 дней.",
        "doctrine_report.column_group_help": "Группа корабля.",
        "doctrine_report.column_ship": "Корабль",
        "doctrine_report.column_ship_help": "Название корабля.",
        "doctrine_report.column_ship_id_help": "ID типа корабля.",
        "doctrine_report.column_fit_id": "Fit ID",
        "doctrine_report.column_fit_id_help": "ID фита доктрины.",
        "doctrine_report.column_price_help": "Цена корабля.",
        "doctrine_report.column_total_cost": "Общая стоимость",
        "doctrine_report.column_total_cost_help": "Общая стоимость фита.",
        "common.market_hub": "Торговый узел",
        "common.select": "Выбор",
        "common.item": "Предмет",
        "common.category": "Категория",
        "common.group": "Группа",
        "common.price": "Цена",
        "low_stock.title": "Низкие запасы {market_name}",
        "low_stock.description": (
            "Эта страница показывает предметы с низким запасом на рынке. "
            "**Days Remaining** показывает, на сколько дней хватит текущего запаса. "
            "**Used In Fits** показывает доктрины, использующие предмет."
        ),
        "low_stock.filters_header": "Фильтры",
        "low_stock.filters_help": "Используйте эти фильтры для настройки вида.",
        "low_stock.item_type_filters": "Фильтры типа предмета",
        "low_stock.doctrine_only": "Только предметы доктрины",
        "low_stock.doctrine_only_help": "Показывать только предметы, используемые в доктрине.",
        "low_stock.tech2_only": "Только Tech II",
        "low_stock.tech2_only_help": "Показывать только предметы Tech II (metaGroupID=2).",
        "low_stock.faction_only": "Только фракционные",
        "low_stock.faction_only_help": "Показывать только фракционные предметы (metaGroupID=4).",
        "low_stock.category_filter": "Фильтр категории",
        "low_stock.select_categories": "Выберите категории",
        "low_stock.select_categories_help": "Выберите одну или несколько категорий.",
        "low_stock.doctrine_fit_filter": "Фильтр доктрины/фита",
        "low_stock.select_doctrine": "Выберите доктрину",
        "low_stock.select_doctrine_help": "Показывать только предметы определённой доктрины.",
        "low_stock.select_fit": "Выберите фит",
        "low_stock.select_fit_help": "Показывать только предметы определённого фита.",
        "low_stock.days_filter": "Фильтр оставшихся дней",
        "low_stock.max_days_remaining": "Максимум дней",
        "low_stock.max_days_remaining_help": "Показывать только предметы с днями не выше этого значения.",
        "low_stock.metric_critical": "Критические предметы (≤3 дня)",
        "low_stock.metric_low": "Низкий запас (3-7 дней)",
        "low_stock.metric_total": "Всего после фильтра",
        "low_stock.subheader_fit": "Низкий запас: {ship_name}",
        "low_stock.subheader_doctrine": "Низкий запас: {doctrine_name}",
        "low_stock.subheader_all": "Предметы с низким запасом",
        "low_stock.column_select_help": "Отметьте предметы для CSV экспорта.",
        "low_stock.column_item_help": "Название предмета.",
        "low_stock.column_volume_remaining": "Остаток",
        "low_stock.column_volume_remaining_help": "Общее количество, доступное на рынке.",
        "low_stock.column_fits": "Фиты",
        "low_stock.column_fits_help": "Сколько фитов можно собрать из этого запаса.",
        "low_stock.column_days": "Дни",
        "low_stock.column_days_help": "Оставшиеся дни по историческому среднему обороту.",
        "low_stock.column_avg_vol": "Средний объём",
        "low_stock.column_avg_vol_help": "Средний дневной оборот за последние 30 дней.",
        "low_stock.column_used_in_fits": "Используется в фитах",
        "low_stock.column_used_in_fits_help": "Доктринные корабли, использующие этот предмет.",
        "low_stock.column_category_help": "Категория предмета.",
        "low_stock.column_group_help": "Группа предмета.",
        "low_stock.export_header": "Экспорт выбранных предметов",
        "low_stock.reset_selections": "Сбросить выбор",
        "low_stock.reset_selections_help": "Очистить все отмеченные строки и экспорт ниже.",
        "low_stock.export_no_selection": "Выберите одну или несколько строк, чтобы включить экспорт.",
        "low_stock.export_qty_caption": (
            "Количество пополняет запас каждого предмета до {days} дней "
            "(средний дневной объём × {days} − текущий запас)."
        ),
        "low_stock.chart_section": "Оставшиеся дни по предметам",
        "low_stock.chart_title": "Дни оставшегося запаса",
        "low_stock.chart_days_label": "Дни",
        "low_stock.chart_critical_level": "Критический уровень (3 дня)",
        "builder_helper.title": "Помощник Builder",
        "builder_helper.description": (
            "Анализ стоимости производства в сравнении с ценой на рынке для фиксированного списка предметов. "
            "Стоимость производства берётся из локально синхронизированного каталога. "
            "ISK/Час = (Локальная цена продажи − Стоимость производства) ÷ Время производства × 3600."
        ),
        "import_helper.title": "Помощник импорта {market_name}",
        "import_helper.description": (
            "Найдите предметы, где локальная цена значительно выше Jita sell. "
            "Прибыль за 30 дней считается как "
            "`(Локальная цена - Jita Sell) * средний дневной оборот * 30`."
        ),
        "import_helper.caption_green": "Зелёные",
        "import_helper.caption_grey": "Серые",
        "import_helper.caption_estimated_price": (
            "{color_label} ячейки показывают оценочные локальные цены на уровне 140% "
            "от Jita sell (нет локальных sell-ордеров)"
        ),
        "import_helper.caption_floored_volume": (
            "{color_label} ячейки показывают объём за 30 дней, принудительно установленный "
            "на 0.5 (недостаточно истории)"
        ),
        "import_helper.filters_header": "Фильтры",
        "import_helper.categories": "Категории",
        "import_helper.categories_help": "Ограничить таблицу одной или несколькими категориями.",
        "import_helper.search_items": "Поиск предметов",
        "import_helper.search_items_help": "Фильтр по имени без учёта регистра.",
        "import_helper.profitable_only": "Только с прибылью",
        "import_helper.profitable_only_help": "Скрыть предметы, где локальная цена не выше Jita sell.",
        "import_helper.min_capital_utilis": "Минимальный Capital Utilis",
        "import_helper.min_capital_utilis_help": "0.10 означает минимум 10% после доставки.",
        "import_helper.min_turnover_30d": "Минимальный оборот за 30 дней",
        "import_helper.min_turnover_30d_help": "Скрыть предметы с оборотом ниже этого значения.",
        "import_helper.shipping_cost_per_m3": "Стоимость доставки за m3",
        "import_helper.shipping_cost_per_m3_help": (
            "Используется для расчёта доставки. Значение по умолчанию берётся из settings.toml."
        ),
        "import_helper.markup_margin": "Наценка",
        "import_helper.markup_margin_help": "Используется для RRP. 0.20 означает 20% выше Jita sell.",
        "import_helper.metric_total_items": "Всего предметов",
        "import_helper.metric_profitable_items": "Прибыльные предметы",
        "import_helper.metric_avg_capital_utilis": "Средний Capital Utilis",
        "import_helper.column_item_help": "Локализованное название предмета, если доступно.",
        "import_helper.column_rrp_help": "Рекомендуемая цена на основе Jita sell и наценки.",
        "import_helper.column_jita_sell_help": "Цена продажи Jita.",
        "import_helper.column_jita_buy_help": "Цена покупки Jita.",
        "import_helper.column_shipping_help": (
            "Считается как объём в m3 умноженный на {shipping_cost_per_m3}."
        ),
        "import_helper.column_profit_30d_help": "Расчёт прибыли за 30 дней.",
        "import_helper.column_turnover_30d_help": "Оборот за 30 дней по цене Jita sell.",
        "import_helper.column_volume_30d_help": "Средний оборот в день, умноженный на 30.",
        "import_helper.column_capital_utilis_help": "Эффективность использования капитала после доставки.",
        "import_helper.column_rrp": "RRP",
        "import_helper.column_jita_sell": "Jita Sell",
        "import_helper.column_jita_buy": "Jita Buy",
        "import_helper.column_shipping": "Доставка",
        "import_helper.column_profit_30d": "Прибыль 30д",
        "import_helper.column_turnover_30d": "Оборот 30д",
        "import_helper.column_volume_30d": "Объём 30д",
        "import_helper.column_capital_utilis": "Capital Utilis",
        "builder_helper.filters_header": "Фильтры",
        "builder_helper.categories": "Категории",
        "builder_helper.categories_help": "Ограничить таблицу одной или несколькими категориями предметов.",
        "builder_helper.search_items": "Поиск предметов",
        "builder_helper.search_items_help": "Фильтр по имени без учёта регистра.",
        "builder_helper.loading": "Загрузка данных Builder…",
        "builder_helper.error_loading_data": "Не удалось загрузить данные Builder. Проверьте локальную базу и попробуйте обновить.",
        "builder_helper.no_data": "Нет доступных данных Builder.",
        "builder_helper.price_basis_label": "Прибыльность на основе",
        "builder_helper.price_basis_avg": "Средняя цена за 30 дней",
        "builder_helper.price_basis_current": "Текущая цена",
        "builder_helper.metric_items": "Предметы",
        "builder_helper.metric_with_build_cost": "Со стоимостью производства",
        "builder_helper.metric_profitable": "Прибыльные (vs локальная цена)",
        "builder_helper.column_item_name": "Название предмета",
        "builder_helper.column_item_name_help": "Название типа предмета.",
        "builder_helper.column_category": "Категория",
        "builder_helper.column_category_help": "Категория предмета.",
        "builder_helper.column_group": "Группа",
        "builder_helper.column_group_help": "Группа предметов.",
        "builder_helper.column_market_sell_price": "Локальная цена продажи",
        "builder_helper.column_market_sell_price_help": "Самая низкая цена продажи на локальном рынке (4-HWWF). Возвращается к Jita × 1,4, если локальных ордеров на продажу нет.",
        "builder_helper.column_jita_sell_price": "Цена продажи Jita",
        "builder_helper.column_jita_sell_price_help": "Цена продажи Jita (Fuzzwork).",
        "builder_helper.column_build_cost": "Стоимость производства",
        "builder_helper.column_build_cost_help": "Общая стоимость производства за единицу из синхронизированного каталога (ME10/TE10, Sotiyo, Null-sec).",
        "builder_helper.column_cap_utils": "Capital Utilis",
        "builder_helper.column_cap_utils_help": "(Локальная цена продажи − Стоимость производства) ÷ Стоимость производства",
        "builder_helper.column_isk_per_hour": "ISK/Час",
        "builder_helper.column_isk_per_hour_help": "(Локальная цена продажи − Стоимость производства) ÷ Время производства × 3600.",
        "builder_helper.column_profit_30d": "Прибыль 30д",
        "builder_helper.column_profit_30d_help": "(Локальная цена продажи − Стоимость производства) × Объём 30д",
        "builder_helper.column_turnover_30d": "Оборот 30д",
        "builder_helper.column_turnover_30d_help": "Цена продажи Jita × Объём 30д",
        "builder_helper.column_volume_30d": "Объём 30д",
        "builder_helper.column_volume_30d_help": "Общий объём торговли за последние 30 дней.",
        "builder_helper.footer": "Стоимость производства берётся из синхронизированного каталога — Sotiyo / Null-sec / Бонус стоимости системы −50% / Индекс производства 3% / без комиссии за сооружение. ME и циклы варьируются по уровню (T1: ME10 / 10 циклов; T2 модули/дроны/заряды: ME0–4 / 5–10 циклов; T2 корабли: ME3 / 3 цикла). Локальная цена продажи возвращается к Jita × 1,4, если локальных ордеров нет.",
        "pricer.title": "Оценщик Winter Coalition",
        "pricer.description": "Оценка предметов и фитов по рыночным данным Jita и {market_name}.",
        "pricer.input_section": "Ввод",
        "pricer.input_placeholder": (
            "Вставьте предметы в одном из следующих форматов:\n\n"
            "Фит EFT:\n"
            "[Hurricane, PVP Fit]\n"
            "Damage Control II\n"
            "1600mm Steel Plates II\n"
            "...\n\n"
            "Через табуляцию (предмет первым):\n"
            "Tritanium\t10000\n"
            "Pyerite\t5000\n\n"
            "Через табуляцию (количество первым):\n"
            "10000\tTritanium\n"
            "5000\tPyerite"
        ),
        "pricer.input_label": "Вставьте фит EFT или список предметов:",
        "pricer.price_items": "Оценить",
        "pricer.fetching_prices": "Получение цен...",
        "pricer.format_label": "Формат",
        "pricer.format_multibuy": "Мультибай/Список",
        "pricer.totals": "Итого",
        "pricer.column_icon": "Иконка",
        "pricer.column_icon_help": "Иконка предмета.",
        "pricer.column_type_id_help": "ID типа.",
        "pricer.column_item_help": "Название предмета.",
        "pricer.column_qty": "Кол-во",
        "pricer.column_qty_help": "Количество.",
        "pricer.column_slot": "Слот",
        "pricer.column_slot_help": "Тип слота.",
        "pricer.column_local_sell": "{market_name} Продажа",
        "pricer.column_local_sell_help": "Минимальная цена продажи за единицу на {market_name}.",
        "pricer.column_local_sell_volume": "{market_name} Объём",
        "pricer.column_local_sell_volume_help": "Объём продаж на {market_name}.",
        "pricer.column_jita_sell": "Jita Продажа",
        "pricer.column_jita_sell_help": "Цена продажи Jita за единицу.",
        "pricer.column_jita_buy": "Jita Покупка",
        "pricer.column_jita_buy_help": "Цена покупки Jita за единицу.",
        "pricer.column_jita_sell_total": "Jita Продажа всего",
        "pricer.column_jita_sell_total_help": "Общая стоимость по ценам продажи Jita.",
        "pricer.column_jita_buy_total": "Jita Покупка всего",
        "pricer.column_jita_buy_total_help": "Общая стоимость по ценам покупки Jita.",
        "pricer.column_local_buy": "{market_name} Покупка",
        "pricer.column_local_buy_help": "Максимальная цена покупки за единицу на {market_name}.",
        "pricer.column_local_sell_total": "{market_name} Продажа всего",
        "pricer.column_local_sell_total_help": "Общая стоимость продаж на {market_name}.",
        "pricer.column_local_buy_total": "{market_name} Покупка всего",
        "pricer.column_local_buy_total_help": "Общая стоимость покупок на {market_name}.",
        "pricer.column_volume": "Объём (м³)",
        "pricer.column_volume_help": "Объём за единицу в м³.",
        "pricer.column_total_volume": "Общий объём (м³)",
        "pricer.column_total_volume_help": "Общий объём (Кол-во × Объём).",
        "pricer.column_category_help": "Категория предмета.",
        "pricer.column_avg_daily_volume": "Сред./день",
        "pricer.column_avg_daily_volume_help": "Средний дневной объём продаж (за 30 дней).",
        "pricer.column_days_of_stock": "Дней запаса",
        "pricer.column_days_of_stock_help": "Дней запаса исходя из средних продаж.",
        "pricer.column_is_doctrine_help": "Предмет используется в доктринальных фитах.",
        "pricer.column_doctrine_ships_help": "Доктринальные корабли, использующие этот предмет.",
        "pricer.metric_local_sell_help": "Общая стоимость по ценам продажи {market_name}.",
        "pricer.metric_local_buy_help": "Общая стоимость по ценам покупки {market_name}.",
        "pricer.metric_jita_sell_help": "Общая стоимость по ценам продажи Jita.",
        "pricer.metric_jita_buy_help": "Общая стоимость по ценам покупки Jita.",
        "pricer.total_volume_label": "Общий объём",
        "pricer.items": "Предметы",
        "pricer.display": "Отображение",
        "pricer.display_item_prices": "цены за штуку",
        "pricer.display_total_prices": "итоговые цены",
        "pricer.display_help": "Переключение между ценами за штуку и итоговыми.",
        "pricer.show_jita_prices": "Показать цены Jita",
        "pricer.show_stock_metrics": "Показать метрики запаса",
        "pricer.show_stock_metrics_help": "Показывать средний дневной объём и дни запаса.",
        "pricer.highlight_doctrine_items": "Выделять доктринальные предметы",
        "pricer.highlight_doctrine_items_help": "Выделять предметы, используемые в доктринальных фитах.",
        "pricer.show_targets": "Показать цели доктрин",
        "pricer.show_targets_help": "Показывать для каждого предмета цель доктрины и местный запас в процентах от этой цели.",
        "pricer.column_target": "Цель",
        "pricer.column_target_help": "Цель доктрины для предмета: MAX(количество на фит × цель фита) по фитам, которые его используют. Пусто, если ни один доктринальный фит на этом рынке не использует предмет.",
        "pricer.column_pct_of_target": "% от цели",
        "pricer.column_pct_of_target_help": "Местный запас в процентах от цели доктрины.",
        "pricer.filter.label": "Фильтры",
        "pricer.filter.below_target": "Ниже цели",
        "pricer.filter.above_jita": "Выше {pct}% цены Jita",
        "pricer.filter.no_matches": "Нет предметов, соответствующих выбранным фильтрам.",
        "pricer.targets_unavailable": "Не удалось загрузить цели доктрин. Столбцы целей и фильтр «Ниже цели» скрыты.",
        "pricer.issues": "Проблемы",
        "pricer.unpriced_items": "⚠️ {count} предметов не удалось оценить",
        # Janice-style appraisal card layout
        "pricer.appraisal.title": "Оценка - {fit_name} @ {market_name}",
        "pricer.appraisal.title_empty": "Новая оценка — вставьте EFT-фит или список предметов",
        "pricer.appraisal.label_created": "Создано",
        "pricer.appraisal.label_priced_at": "Оценено на",
        "pricer.appraisal.label_volume": "Объём",
        "pricer.appraisal.label_buy": "Покупка",
        "pricer.appraisal.label_split": "Смешанно",
        "pricer.appraisal.label_sell": "Продажа",
        "pricer.appraisal.fit_name_default": "Мультибай",
        "pricer.appraisal.action_download": "📥 Скачать CSV",
        "pricer.appraisal.action_reset": "🔄 Сбросить",
        # Fit Availability
        "pricer.fits.section_header": "Доступность фита",
        "pricer.fits.headline_unit": "фитов доступно",
        "pricer.fits.headline_zero_label": "Из текущего запаса фитов нет",
        "pricer.fits.metric_items_in_fit": "Предметов в фите",
        "pricer.fits.metric_bottleneck": "Ограничивающие предметы",
        "pricer.fits.metric_total_isk": "Итого @ локальная продажа",
        "pricer.fits.toggle_equivalents": "Учитывать фракционные эквиваленты",
        "pricer.fits.toggle_equivalents_help": (
            "Суммировать запас по фракционно-эквивалентным модулям (например, все варианты Heavy Pulse Laser II)."
        ),
        "pricer.fits.equivalents_unavailable": (
            "Поиск эквивалентов недоступен; используется исходный запас."
        ),
        "pricer.fits.bottleneck_caption": (
            "Ограничение: {name} — есть {stock}, нужно {required} на фит."
        ),
        "pricer.fits.callout_zero": "Доступных фитов нет. Ограничивающие предметы:",
        "pricer.fits.callout_low": "Доступно лишь {count} фитов. Ограничивающие предметы:",
        "pricer.fits.callout_more": "+ ещё {count}",
        "pricer.fits.column_required": "На фит",
        "pricer.fits.column_in_stock": "В запасе",
        "pricer.fits.column_fits_possible": "Фитов",
        "pricer.fits.column_status": "Статус",
        "pricer.fits.column_equivalents": "🔄",
        "pricer.fits.column_equivalents_help": "Запас учитывает фракционно-эквивалентные модули.",
        "pricer.fits.total_isk_partial": "(частично: {count} предмет без цены)",
        "pricer.fits.total_isk_partial_plural": "(частично: {count} предметов без цены)",
        "pricer.fits.stock_unknown_warning": (
            "У {count} предмета неизвестный запас (нет локальных рыночных данных); число доступных фитов может быть занижено."
        ),
        "pricer.fits.stock_unknown_warning_plural": (
            "У {count} предметов неизвестный запас (нет локальных рыночных данных); число доступных фитов может быть занижено."
        ),
        "pricer.jita_provider_failed": (
            "Цены Jita недоступны для {count} предмета(ов); их столбцы Jita показывают 0."
        ),
        "pricer.error_processing": (
            "Не удалось оценить. Проверьте формат ввода и повторите попытку; "
            "подробности в журнале приложения."
        ),
        "build_costs.title": "Инструмент стоимости производства",
        "build_costs.category_label": "Выберите категорию",
        "build_costs.category_placeholder": "Корабль",
        "build_costs.category_help": "Выберите категорию для фильтра групп и предметов.",
        "build_costs.group_label": "Выберите группу",
        "build_costs.item_label": "Выберите предмет",
        "build_costs.runs_label": "Прогонов",
        "build_costs.me_label": "ME",
        "build_costs.te_label": "TE",
        "build_costs.material_price_source_label": "Выберите источник цен материалов",
        "build_costs.material_price_source_help": (
            "Источник цен материалов для расчёта. ESI Average — это средняя цена CCP в "
            "окне производства, Jita Sell — минимальная цена продажи в Jita, а Jita Buy "
            "— максимальная цена покупки в Jita."
        ),
        "build_costs.price_source_esi_average": "Средняя ESI",
        "build_costs.price_source_jita_sell": "Продажа Jita",
        "build_costs.price_source_jita_buy": "Покупка Jita",
        "market_stats.mineral_price_comparison": "Сравнение цен на минералы",
        "market_stats.isotope_and_fuel_block_comparison": "Изотопы и топливные блоки",
        "market_stats.pill_filter_label": "Фильтр категорий",
        "market_stats.pill_all": "Все",
        "market_stats.pill_ships": "Корабли",
        "market_stats.pill_doctrine_ships": "Доктринные корабли",
        "market_stats.pill_modules": "Модули",
        "market_stats.pill_materials": "Материалы",
        "build_costs.show_closed_structures_label": "Показывать закрытые структуры",
        "build_costs.show_closed_structures_help": "Показывать структуры, закрытые для публичного доступа.",
        "build_costs.recalculate_for_structure": "Пересчитайте, чтобы увидеть стоимость для {structure}.",
        "build_costs.structure_compare_label": "Структуры",
        "build_costs.structure_compare_placeholder": "Все структуры",
        "build_costs.structure_compare_help": (
            "Выберите структуру для сравнения стоимости производства. Оставьте пустым, чтобы "
            "показать все структуры."
        ),
        "build_costs.parameters_changed": (
            "⚠️ Параметры изменились. Нажмите «Пересчитать» для обновления результатов."
        ),
        "build_costs.calculate": "Рассчитать",
        "build_costs.recalculate": "Пересчитать",
        "build_costs.calculate_help": "Нажмите для расчёта стоимости выбранного предмета.",
        "build_costs.industry_indexes_last_updated": "Промышленные индексы обновлены: {timestamp}",
        "build_costs.progress_start": "Получение данных из {total} структур...",
        "build_costs.progress_fetching": "Получение {current} из {total} структур: {structure}",
        "build_costs.no_results": (
            "Результатов нет. Вероятно, есть проблема с внешним API промышленных данных. "
            "Попробуйте позже."
        ),
        "build_costs.header": "Стоимость производства для {item_name}",
        "build_costs.summary": (
            "Стоимость производства для {item_name}: {runs} прогонов, {me} ME, {te} TE, "
            "источник цен материалов {price_source} (type_id: {type_id})"
        ),
        "build_costs.metric_build_cost_per_unit": "Стоимость за единицу",
        "build_costs.metric_build_cost_per_unit_help": "На основе самой дешёвой структуры: {structure}",
        "build_costs.metric_total_build_cost": "Общая стоимость производства",
        "build_costs.materials_job_cost": "**Материалы:** {materials} ISK | **Стоимость работы:** {job_cost} ISK",
        "build_costs.market_price_summary": (
            "**Цена {market_name}:** <span style='color: orange;'>{price} ISK</span> "
            "(прибыль: {profit} ISK | {margin}%)"
        ),
        "build_costs.no_market_price": "Данные о цене {market_name} для этого предмета не найдены",
        "build_costs.jita_price_summary": (
            "**Цена Jita:** <span style='color: orange;'>{price} ISK</span> "
            "(прибыль: {profit} ISK | {margin}%)"
        ),
        "build_costs.no_jita_price": "Данные о цене Jita для этого предмета не найдены",
        "build_costs.super_note": (
            '<span style="font-weight: bold;">Примечание:</span> '
            '<span style="color: orange;">Показаны только структуры, настроенные для '
            "строительства supercapital.</span>"
        ),
        "build_costs.material_breakdown": "Разбор материалов",
        "build_costs.material_breakdown_for_structure": "Разбор материалов: {structure}",
        "build_costs.material_breakdown_selector": "Выберите структуру для просмотра материалов",
        "build_costs.material_breakdown_selector_help": (
            "Выберите структуру, чтобы увидеть подробные количества и стоимость материалов."
        ),
        "build_costs.material_breakdown_missing": "Данные по структуре не найдены: {structure}",
        "build_costs.material_breakdown_summary": (
            "Стоимость материалов для {item}: <span style='color: orange;'>**{cost} ISK**</span> "
            "(*{volume} m3*) - {price_source}"
        ),
        "build_costs.material_breakdown_tip": (
            "💡 **Совет:** Эти данные можно скачать в CSV через иконку загрузки (⬇️) в правом "
            "верхнем углу таблицы."
        ),
        "build_costs.selected_structure": "Выбранная структура",
        "build_costs.empty_subheader": "Инструмент стоимости производства WC Markets",
        "build_costs.empty_description": (
            "Выберите категорию, группу и предмет на боковой панели, чтобы рассчитать стоимость "
            "производства. Результаты считаются для всех структур в базе и сортируются по "
            "общей стоимости. Также можно сравнить с конкретной структурой и посмотреть разбор "
            "материалов."
        ),
        "build_costs.tool_description": """
    - <span style="font-weight: bold; color: orange;">Прогонов:</span> Количество прогонов для расчёта.
    - <span style="font-weight: bold; color: orange;">ME:</span> Материальная эффективность чертежа. (по умолчанию 0)
    - <span style="font-weight: bold; color: orange;">TE:</span> Временная эффективность чертежа. (по умолчанию 0)
    - <span style="font-weight: bold; color: orange;">Источник цен материалов:</span> Источник цен, используемых в расчётах.
        - *Средняя ESI* — средняя цена CCP в окне производства.
        - *Продажа Jita* — минимальная цена продажи в Jita.
        - *Покупка Jita* — максимальная цена покупки в Jita.
    - <span style="font-weight: bold; color: orange;">Структура:</span> Структура для сравнения стоимости. (необязательно)
    - <span style="font-weight: bold; color: orange;">Навыки:</span> Предполагается, что все навыки на уровне 5.
    """,
        "build_costs.no_buildable_items": (
            "Для группы {group_name} не найдено производимых предметов. Возможно, отсутствует "
            "таблица SDE, например `industryActivityProducts`. Попробуйте синхронизацию или "
            "выберите другую группу."
        ),
        "build_costs.load_items_error": "Не удалось загрузить предметы для группы: {error}",
        "build_costs.invalid_selected_item": "Выбранный предмет {item_name} нельзя производить",
        "build_costs.item_not_found": "Выбранный предмет {item_name} не найден в базе типов",
        "build_costs.invalid_item": "Некорректный предмет: {error}",
        "build_costs.select_valid_item": (
            "Выбранный предмет {item_name} нельзя производить. Пожалуйста, выберите корректный "
            "предмет на боковой панели."
        ),
        "build_costs.unknown_type": "Неизвестно ({type_id})",
        "build_costs.special_group_sovereignty_hub": "Центр суверенитета",
        "build_costs.column_structure": "Структура",
        "build_costs.column_structure_help": "Название структуры.",
        "build_costs.column_structure_type": "Тип",
        "build_costs.column_units": "Единицы",
        "build_costs.column_units_help": "Количество произведённых единиц.",
        "build_costs.column_total_cost": "Общая стоимость",
        "build_costs.column_total_cost_help": "Общая стоимость производства этих единиц.",
        "build_costs.column_cost_per_unit": "Стоимость за единицу",
        "build_costs.column_cost_per_unit_help": "Стоимость производства одной единицы.",
        "build_costs.column_material_cost": "Стоимость материалов",
        "build_costs.column_material_cost_help": "Общая стоимость материалов.",
        "build_costs.column_total_job_cost": "Общая стоимость работы",
        "build_costs.column_total_job_cost_help": (
            "Общая стоимость работы, включая налог сооружения, сбор SCC и индекс системы."
        ),
        "build_costs.column_facility_tax": "Налог сооружения",
        "build_costs.column_facility_tax_help": "Стоимость налога сооружения.",
        "build_costs.column_scc_surcharge": "Сбор SCC",
        "build_costs.column_scc_surcharge_help": "Стоимость сбора SCC.",
        "build_costs.column_system_cost_index": "Индекс стоимости",
        "build_costs.column_rigs": "Риги",
        "build_costs.column_rigs_help": "Риги, установленные на структуре.",
        "build_costs.column_comparison_cost": "Сравнительная стоимость",
        "build_costs.column_comparison_cost_help": "Разница с общей стоимостью выбранной структуры.",
        "build_costs.column_comparison_cost_per_unit": "Сравнительная стоимость за единицу",
        "build_costs.column_comparison_cost_per_unit_help": (
            "Разница со стоимостью за единицу выбранной структуры."
        ),
        "build_costs.column_material_help": "Название требуемого материала.",
        "build_costs.column_quantity": "Количество",
        "build_costs.column_quantity_help": "Требуемое количество материала.",
        "build_costs.column_volume_per_unit": "Объём/единица",
        "build_costs.column_volume_per_unit_help": "Объём на единицу материала (m3).",
        "build_costs.column_total_volume": "Общий объём",
        "build_costs.column_total_volume_help": "Общий объём этого материала (m3).",
        "build_costs.column_unit_price": "Цена за единицу",
        "build_costs.column_unit_price_help": "Стоимость единицы материала (ISK).",
        "build_costs.column_total_cost_materials_help": "Общая стоимость этого материала (ISK).",
        "build_costs.column_percent_total": "% от итога",
        "build_costs.column_percent_total_help": "Доля в общей стоимости материалов.",
        "build_costs.data_source_description": (
            "Сохраненные производственные стоимости загружаются напрямую из рыночной базы данных. "
            "Используйте боковую панель, чтобы фильтровать кэшированные строки по категории, группе и предмету."
        ),
        "build_costs.quantity_label": "Количество",
        "build_costs.quantity_help": "Множитель, применяемый к сохраненной стоимости производства за единицу.",
        "build_costs.no_cost_data": (
            "В этой рыночной базе данных не найдено сохраненных строк стоимости производства. "
            "Запустите backend-задачу сбора builder_costs и синхронизируйте рыночную БД, затем перезагрузите страницу."
        ),
        "build_costs.no_cost_data_for_item": (
            "Для type_id {type_id} не найдено сохраненной строки стоимости производства."
        ),
        "build_costs.db_summary": (
            "Сохраненные данные производства для {item_name}. Количество: {quantity}, сохраненный ME: {me}, "
            "сохраненные runs: {runs}, type_id: {type_id}."
        ),
        "build_costs.metric_build_time_per_unit": "Время производства за единицу",
        "build_costs.metric_total_build_time": "Общее время производства",
        "build_costs.cost_updated": "Сохраненная стоимость производства обновлена: {fetched_at}",
        "build_costs.detail_header": "Сохраненная стоимость производства",
        "build_costs.group_catalog_header": "Сохраненные стоимости производства в {group_name}",
        "build_costs.not_available": "Н/Д",
        "build_costs.column_build_time_per_unit": "Время / единица",
        "build_costs.column_total_build_time": "Общее время",
        "build_costs.column_cached_me": "Сохраненный ME",
        "build_costs.column_cached_runs": "Сохраненные runs",
        "build_costs.column_fetched_at": "Получено",
    },
    "es": {
        "pricer.stock.status": "Estado del stock",
        "pricer.stock.critical": "Nivel crítico",
        "pricer.stock.understocked": "Stock insuficiente",
        "pricer.stock.healthy": "Stock saludable",
        "market_stats.thirty_day_market_stats": "Estadísticas del mercado de 30 días (haz clic para contraer)",
        "app.page_title": "Mercados WinterCo",
        "app.language_label": "Idioma",
        "nav.section.market_stats": "Estadisticas del Mercado",
        "nav.section.analysis_tools": "Herramientas de Analisis",
        "nav.section.data": "Datos",
        "nav.page.market_stats": "📈Estadisticas",
        "nav.page.low_stock": "⚠️Stock Bajo",
        "nav.page.import_helper": "📦Asistente de Importacion",
        "nav.page.builder_helper": "🔨Builder Helper",
        "nav.page.doctrine_status": "⚔️Estado de Doctrina",
        "nav.page.doctrine_report": "📝Informe de Doctrina",
        "nav.page.build_costs": "🏗️Costes de Fabricacion",
        "nav.page.pricer": "🏷️Calculadora",
        "nav.page.downloads": "📥Descargas",
        "nav.page.market_dashboard": "📊 Panel",
        "dashboard.title": "Panel de mercado {market_name}",
        "dashboard.market_overview": "Resumen del mercado",
        "dashboard.commodity_tables": "Tablas de materias primas",
        "dashboard.market_activity": "Actividad del mercado",
        "dashboard.kpi_total_market_value": "Valor total del mercado",
        "dashboard.kpi_active_sell_orders": "\u00d3rdenes de venta activas",
        "dashboard.kpi_active_buy_orders": "\u00d3rdenes de compra activas",
        "dashboard.kpi_items_listed": "Art\u00edculos listados",
        "dashboard.kpi_last_updated": "\u00daltima actualizaci\u00f3n",
        "dashboard.doctrine_ships": "Naves de doctrina \u2014 Stock vs Objetivo",
        "dashboard.popular_modules": "M\u00f3dulos populares \u2014 Demanda y precios",
        "dashboard.column_target": "Objetivo",
        "dashboard.column_ship_hulls": "Cascos",
        "dashboard.column_fits_available": "Fits disp.",
        "dashboard.column_status": "Estado",
        "dashboard.column_target_pct": "% Objetivo de fits",
        "dashboard.column_qty_needed": "Cant. necesaria",
        "dashboard.column_fits": "Fits",
        "dashboard.doctrine_modules": "M\u00f3dulos de doctrina \u2014 Stock y Objetivos",
        "dashboard.filter_label": "Filtro",
        "dashboard.filter_low_stock": "Stock bajo",
        "dashboard.filter_all": "Todo",
        "dashboard.filter_showing": "Mostrando:",
        "dashboard.shortcut_key": "Botones de fila: {market_icon} abre {market_stats} · {doctrine_icon} abre {doctrine_status}",
        "doctrine_status.module_filter_banner": "Mostrando fits que usan **{module_name}** ({fit_count} fits)",
        "nav.back_to_dashboard": "← Panel",
        "doctrine_status.ship_filter_banner": "Mostrando **{ship_name}** ({fit_count} fits)",
        "doctrine_status.show_all_fits": "✕ Mostrar todos los fits",
        "doctrine_status.module_filter_unavailable": "No hay información de fits disponible para el ID de módulo {module_id}. No se puede aplicar el filtro de módulo.",
        "doctrine_status.title": "Estado de Doctrina de {market_name}",
        "doctrine_status.tab_market_stock": "Stock de Mercado",
        "doctrine_status.tab_fit_details": "Detalles del Fit",
        "doctrine_status.show_fit_details": "Mostrar detalles del fit",
        "doctrine_status.low_stock_modules": "Modulos con Stock Bajo",
        "doctrine_status.no_fits": "No se encontraron fits de doctrina en la base de datos.",
        "doctrine_status.selected_items_help": (
            "Haga clic en el icono de copia para copiar los objetos seleccionados al portapapeles "
            "en formato Eve Multibuy/JEve Assets stockpiles."
        ),
        "doctrine_report.subtitle": "Estado del mercado de {market_name} por doctrina de flota",
        "doctrine_report.no_data": "No hay datos para mostrar",
        "doctrine_report.metric_total_fits": "Fits Totales Disponibles",
        "doctrine_report.metric_total_hulls": "Cascos Totales",
        "doctrine_report.metric_avg_target_pct": "Promedio del Objetivo %",
        "doctrine_report.stock_status": "Estado de Stock",
        "doctrine_report.no_fits": "No se encontraron fits de doctrina en la base de datos.",
        "doctrine_report.select_doctrine": "Selecciona una doctrina",
        "common.market_hub": "Hub de mercado",
        "common.select": "Seleccionar",
        "common.item": "Articulo",
        "common.category": "Categoria",
        "common.group": "Grupo",
        "common.price": "Precio",
        "low_stock.title": "Herramienta de Stock Bajo de {market_name}",
        "low_stock.description": (
            "Esta pagina muestra los articulos con poco stock en el mercado. "
            "La columna **Days Remaining** estima cuantos dias dura el stock actual "
            "segun el volumen historico medio."
        ),
        "low_stock.filters_header": "Filtros",
        "builder_helper.title": "Asistente de Builder",
        "builder_helper.description": (
            "Análisis de costes de fabricación vs. precio del mercado para una lista fija de artículos. "
            "Los costes de fabricación se leen del catálogo sincronizado localmente. "
            "ISK/Hora = (Precio de venta local − Coste de fabricación) ÷ Tiempo de fabricación × 3600."
        ),
        "import_helper.title": "Asistente de Importacion de {market_name}",
        "import_helper.description": (
            "Descubre articulos cuyo precio local esta muy por encima del Jita sell. "
            "El beneficio de 30D usa `(Precio local - Jita Sell) * volumen diario medio * 30`, el RRP usa "
            "`Jita Sell * (1 + margen)` y Cap Utilis usa "
            "`((Precio local - Jita Sell) - envio) / Jita Sell`."
        ),
        "import_helper.caption_green": "Verde",
        "import_helper.caption_grey": "Gris",
        "import_helper.caption_estimated_price": (
            "Las celdas {color_label} muestran precios locales estimados al 140 % "
            "del Jita sell (sin ordenes locales de venta)"
        ),
        "import_helper.caption_floored_volume": (
            "Las celdas {color_label} muestran volumen 30D ajustado a 0.5 "
            "(historial insuficiente)"
        ),
        "import_helper.filters_header": "Filtros",
        "import_helper.categories": "Categorias",
        "import_helper.categories_help": "Limita la tabla a una o varias categorias.",
        "import_helper.search_items": "Buscar articulos",
        "import_helper.search_items_help": "Filtro por nombre sin distinguir mayusculas.",
        "import_helper.profitable_only": "Solo beneficio positivo",
        "import_helper.profitable_only_help": (
            "Oculta articulos cuyo precio local no supera el Jita sell."
        ),
        "import_helper.min_capital_utilis": "Capital Utilis minimo",
        "import_helper.min_capital_utilis_help": (
            "0.10 significa al menos un 10 % de utilizacion de capital tras el envio."
        ),
        "import_helper.min_turnover_30d": "Rotacion minima 30D",
        "import_helper.min_turnover_30d_help": (
            "Oculta articulos cuya rotacion de 30D este por debajo de este valor."
        ),
        "import_helper.shipping_cost_per_m3": "Coste de envio por m3",
        "import_helper.shipping_cost_per_m3_help": (
            "Se usa para calcular el envio. El valor por defecto viene de settings.toml."
        ),
        "import_helper.markup_margin": "Margen",
        "import_helper.markup_margin_help": "Se usa para el RRP. 0.20 significa un 20 % sobre Jita sell.",
        "import_helper.metric_total_items": "Articulos Totales",
        "import_helper.metric_profitable_items": "Articulos Rentables",
        "import_helper.metric_avg_capital_utilis": "Capital Utilis Medio",
        "import_helper.column_item_help": "Nombre localizado del articulo cuando este disponible.",
        "import_helper.column_rrp_help": "Precio recomendado basado en Jita sell y el margen.",
        "import_helper.column_jita_sell_help": "Precio percentil de venta en Jita.",
        "import_helper.column_jita_buy_help": "Precio percentil de compra en Jita.",
        "import_helper.column_shipping_help": (
            "Se calcula como el volumen del articulo en m3 multiplicado por {shipping_cost_per_m3}."
        ),
        "import_helper.column_profit_30d_help": (
            "Se calcula como (precio local - Jita sell) multiplicado por el volumen diario medio y por 30."
        ),
        "import_helper.column_turnover_30d_help": (
            "Unidades vendidas en 30 dias multiplicadas por el precio Jita sell."
        ),
        "import_helper.column_volume_30d_help": (
            "Se calcula como el volumen diario medio multiplicado por 30."
        ),
        "import_helper.column_capital_utilis_help": (
            "Se calcula como ((precio local - Jita sell) - envio) dividido por Jita sell."
        ),
        "import_helper.column_rrp": "RRP",
        "import_helper.column_jita_sell": "Jita Sell",
        "import_helper.column_jita_buy": "Jita Buy",
        "import_helper.column_shipping": "Envio",
        "import_helper.column_profit_30d": "Beneficio 30D",
        "import_helper.column_turnover_30d": "Rotacion 30D",
        "import_helper.column_volume_30d": "Volumen 30D",
        "import_helper.column_capital_utilis": "Capital Utilis",
        "builder_helper.filters_header": "Filtros",
        "builder_helper.categories": "Categorías",
        "builder_helper.categories_help": "Limitar la tabla a una o más categorías de artículos.",
        "builder_helper.search_items": "Buscar artículos",
        "builder_helper.search_items_help": "Filtro por nombre sin distinguir mayúsculas.",
        "builder_helper.loading": "Cargando datos de Builder…",
        "builder_helper.error_loading_data": "Error al cargar datos del Builder. Verifica la base local e inténtalo de nuevo.",
        "builder_helper.no_data": "No hay datos del constructor disponibles.",
        "builder_helper.price_basis_label": "Rentabilidad basada en",
        "builder_helper.price_basis_avg": "Precio medio 30 días",
        "builder_helper.price_basis_current": "Precio actual",
        "builder_helper.metric_items": "Artículos",
        "builder_helper.metric_with_build_cost": "Con coste de fabricación",
        "builder_helper.metric_profitable": "Rentables (vs venta local)",
        "builder_helper.column_item_name": "Nombre del artículo",
        "builder_helper.column_item_name_help": "Nombre del tipo de artículo.",
        "builder_helper.column_category": "Categoría",
        "builder_helper.column_category_help": "Categoría del artículo.",
        "builder_helper.column_group": "Grupo",
        "builder_helper.column_group_help": "Grupo de artículos.",
        "builder_helper.column_market_sell_price": "Precio de venta local",
        "builder_helper.column_market_sell_price_help": "Precio de venta más bajo en el mercado local (4-HWWF). Vuelve a Jita × 1,4 si no hay órdenes de venta locales.",
        "builder_helper.column_jita_sell_price": "Precio de venta Jita",
        "builder_helper.column_jita_sell_price_help": "Precio de venta Jita (Fuzzwork).",
        "builder_helper.column_build_cost": "Coste de fabricación",
        "builder_helper.column_build_cost_help": "Coste total de fabricación por unidad del catálogo sincronizado (ME10/TE10, Sotiyo, Null-sec).",
        "builder_helper.column_cap_utils": "Capital Utilis",
        "builder_helper.column_cap_utils_help": "(Precio de venta local − Coste de fabricación) ÷ Coste de fabricación",
        "builder_helper.column_isk_per_hour": "ISK/Hora",
        "builder_helper.column_isk_per_hour_help": "(Precio de venta local − Coste de fabricación) ÷ Tiempo de fabricación × 3600.",
        "builder_helper.column_profit_30d": "Beneficio 30D",
        "builder_helper.column_profit_30d_help": "(Precio de venta local − Coste de fabricación) × Volumen 30D",
        "builder_helper.column_turnover_30d": "Rotación 30D",
        "builder_helper.column_turnover_30d_help": "Precio de venta Jita × Volumen 30D",
        "builder_helper.column_volume_30d": "Volumen 30D",
        "builder_helper.column_volume_30d_help": "Volumen total comercializado en los últimos 30 días.",
        "builder_helper.footer": "Los costes de fabricación provienen del catálogo sincronizado — Sotiyo / Null-sec / bonificación de coste del sistema −50% / índice de fabricación 3% / sin impuesto de instalación. ME y ciclos varían según el nivel (T1: ME10 / 10 ciclos; T2 módulos/drones/cargas: ME0–4 / 5–10 ciclos; T2 naves: ME3 / 3 ciclos). El precio de venta local vuelve a Jita × 1,4 cuando no hay órdenes de venta locales.",
        "pricer.title": "Tasador Winter Coalition",
        "pricer.description": "Tasa objetos y fittings usando datos de mercado de Jita y {market_name}.",
        "pricer.input_section": "Entrada",
        "pricer.input_placeholder": (
            "Pega los objetos aquí en uno de estos formatos:\n\n"
            "Fitting EFT:\n"
            "[Hurricane, PVP Fit]\n"
            "Damage Control II\n"
            "1600mm Steel Plates II\n"
            "...\n\n"
            "Separado por tabuladores (objeto primero):\n"
            "Tritanium\t10000\n"
            "Pyerite\t5000\n\n"
            "Separado por tabuladores (cantidad primero):\n"
            "10000\tTritanium\n"
            "5000\tPyerite"
        ),
        "pricer.input_label": "Pega un fitting EFT o lista de objetos:",
        "pricer.price_items": "Tasar objetos",
        "pricer.fetching_prices": "Obteniendo precios...",
        "pricer.format_label": "Formato",
        "pricer.format_multibuy": "Multibuy/Lista de objetos",
        "pricer.totals": "Totales",
        "pricer.column_icon": "Icono",
        "pricer.column_icon_help": "Icono del objeto.",
        "pricer.column_type_id_help": "ID de tipo.",
        "pricer.column_item_help": "Nombre del objeto.",
        "pricer.column_qty": "Cant.",
        "pricer.column_qty_help": "Cantidad.",
        "pricer.column_slot": "Slot",
        "pricer.column_slot_help": "Tipo de slot.",
        "pricer.column_local_sell": "Venta {market_name}",
        "pricer.column_local_sell_help": "Precio mínimo de venta por unidad en {market_name}.",
        "pricer.column_local_sell_volume": "Vol {market_name}",
        "pricer.column_local_sell_volume_help": "Volumen de venta en {market_name}.",
        "pricer.column_jita_sell": "Venta Jita",
        "pricer.column_jita_sell_help": "Precio de venta Jita por unidad.",
        "pricer.column_jita_buy": "Compra Jita",
        "pricer.column_jita_buy_help": "Precio de compra Jita por unidad.",
        "pricer.column_jita_sell_total": "Total venta Jita",
        "pricer.column_jita_sell_total_help": "Valor total a precios de venta Jita.",
        "pricer.column_jita_buy_total": "Total compra Jita",
        "pricer.column_jita_buy_total_help": "Valor total a precios de compra Jita.",
        "pricer.column_local_buy": "Compra {market_name}",
        "pricer.column_local_buy_help": "Precio máximo de compra por unidad en {market_name}.",
        "pricer.column_local_sell_total": "Total venta {market_name}",
        "pricer.column_local_sell_total_help": "Valor total de ventas en {market_name}.",
        "pricer.column_local_buy_total": "Total compra {market_name}",
        "pricer.column_local_buy_total_help": "Valor total de compras en {market_name}.",
        "pricer.column_volume": "Vol (m³)",
        "pricer.column_volume_help": "Volumen por unidad en m³.",
        "pricer.column_total_volume": "Vol total (m³)",
        "pricer.column_total_volume_help": "Volumen total (Cant. × Volumen).",
        "pricer.column_category_help": "Categoría del objeto.",
        "pricer.column_avg_daily_volume": "Med/Día",
        "pricer.column_avg_daily_volume_help": "Volumen medio diario de ventas (30 días).",
        "pricer.column_days_of_stock": "Días de stock",
        "pricer.column_days_of_stock_help": "Días de stock restantes según las ventas medias.",
        "pricer.column_is_doctrine_help": "Objeto usado en fittings de doctrina.",
        "pricer.column_doctrine_ships_help": "Naves de doctrina que usan este objeto.",
        "pricer.metric_local_sell_help": "Valor total a precios de venta de {market_name}.",
        "pricer.metric_local_buy_help": "Valor total a precios de compra de {market_name}.",
        "pricer.metric_jita_sell_help": "Valor total a precios de venta Jita.",
        "pricer.metric_jita_buy_help": "Valor total a precios de compra Jita.",
        "pricer.total_volume_label": "Volumen total",
        "pricer.items": "Objetos",
        "pricer.display": "Visualización",
        "pricer.display_item_prices": "precios unitarios",
        "pricer.display_total_prices": "precios totales",
        "pricer.display_help": "Alternar entre precios unitarios y totales.",
        "pricer.show_jita_prices": "Mostrar precios Jita",
        "pricer.show_stock_metrics": "Mostrar métricas de stock",
        "pricer.show_stock_metrics_help": "Mostrar volumen medio diario y días de stock.",
        "pricer.highlight_doctrine_items": "Resaltar objetos de doctrina",
        "pricer.highlight_doctrine_items_help": "Resaltar objetos usados en fittings de doctrina.",
        "pricer.show_targets": "Mostrar objetivos de doctrina",
        "pricer.show_targets_help": "Mostrar el objetivo de doctrina de cada objeto y el stock local como porcentaje de ese objetivo.",
        "pricer.column_target": "Objetivo",
        "pricer.column_target_help": "Objetivo de doctrina para este objeto: MAX(cantidad por fitting × objetivo del fitting) entre los fittings que lo usan. Vacío si ningún fitting de doctrina de este mercado usa el objeto.",
        "pricer.column_pct_of_target": "% del objetivo",
        "pricer.column_pct_of_target_help": "Stock local como porcentaje del objetivo de doctrina.",
        "pricer.filter.label": "Filtros",
        "pricer.filter.below_target": "Por debajo del objetivo",
        "pricer.filter.above_jita": "Por encima del {pct}% del precio de Jita",
        "pricer.filter.no_matches": "Ningún objeto coincide con los filtros seleccionados.",
        "pricer.targets_unavailable": "No se pudieron cargar los objetivos de doctrina. Las columnas de objetivo y el filtro «Por debajo del objetivo» están ocultos.",
        "pricer.issues": "Incidencias",
        "pricer.unpriced_items": "⚠️ No se pudieron tasar {count} objetos",
        # Janice-style appraisal card layout
        "pricer.appraisal.title": "Tasación - {fit_name} @ {market_name}",
        "pricer.appraisal.title_empty": "Nueva tasación — pega un fit EFT o lista de objetos",
        "pricer.appraisal.label_created": "Creada",
        "pricer.appraisal.label_priced_at": "Tasada en",
        "pricer.appraisal.label_volume": "Volumen",
        "pricer.appraisal.label_buy": "Compra",
        "pricer.appraisal.label_split": "Mixto",
        "pricer.appraisal.label_sell": "Venta",
        "pricer.appraisal.fit_name_default": "Multibuy",
        "pricer.appraisal.action_download": "📥 Descargar CSV",
        "pricer.appraisal.action_reset": "🔄 Reiniciar",
        # Fit Availability
        "pricer.fits.section_header": "Disponibilidad del fit",
        "pricer.fits.headline_unit": "fits disponibles",
        "pricer.fits.headline_zero_label": "No hay fits disponibles con el stock actual",
        "pricer.fits.metric_items_in_fit": "Objetos en el fit",
        "pricer.fits.metric_bottleneck": "Objetos limitantes",
        "pricer.fits.metric_total_isk": "Coste total @ venta local",
        "pricer.fits.toggle_equivalents": "Usar equivalentes de facción",
        "pricer.fits.toggle_equivalents_help": (
            "Agregar stock entre módulos equivalentes de facción (p. ej. todas las variantes Heavy Pulse Laser II)."
        ),
        "pricer.fits.equivalents_unavailable": (
            "Búsqueda de equivalentes no disponible; usando stock bruto."
        ),
        "pricer.fits.bottleneck_caption": (
            "Cuello de botella: {name} — hay {stock}, se necesitan {required} por fit."
        ),
        "pricer.fits.callout_zero": "No hay fits disponibles. Objetos limitantes:",
        "pricer.fits.callout_low": "Solo {count} fits disponibles. Objetos limitantes:",
        "pricer.fits.callout_more": "+{count} más",
        "pricer.fits.column_required": "Por fit",
        "pricer.fits.column_in_stock": "En stock",
        "pricer.fits.column_fits_possible": "Fits",
        "pricer.fits.column_status": "Estado",
        "pricer.fits.column_equivalents": "🔄",
        "pricer.fits.column_equivalents_help": "El stock incluye módulos equivalentes de facción.",
        "pricer.fits.total_isk_partial": "(parcial: {count} objeto sin precio)",
        "pricer.fits.total_isk_partial_plural": "(parcial: {count} objetos sin precio)",
        "pricer.fits.stock_unknown_warning": (
            "{count} objeto tiene stock desconocido (sin datos de mercado local); los fits disponibles pueden estar subestimados."
        ),
        "pricer.fits.stock_unknown_warning_plural": (
            "{count} objetos tienen stock desconocido (sin datos de mercado local); los fits disponibles pueden estar subestimados."
        ),
        "pricer.jita_provider_failed": (
            "Precios de Jita no disponibles para {count} objeto(s); sus columnas Jita muestran 0."
        ),
        "pricer.error_processing": (
            "Fallo al tasar. Comprueba el formato de entrada e inténtalo de nuevo; "
            "los detalles están en el registro de la aplicación."
        ),
        "build_costs.title": "Herramienta de Costes de Fabricacion",
        "build_costs.category_label": "Selecciona una categoria",
        "build_costs.category_placeholder": "Nave",
        "build_costs.category_help": "Selecciona una categoria para filtrar grupos y articulos.",
        "build_costs.group_label": "Selecciona un grupo",
        "build_costs.item_label": "Selecciona un articulo",
        "build_costs.runs_label": "Runs",
        "build_costs.me_label": "ME",
        "build_costs.te_label": "TE",
        "build_costs.material_price_source_label": "Selecciona una fuente de precio de materiales",
        "build_costs.material_price_source_help": (
            "Fuente de precios de materiales usada en los calculos. ESI Average es el precio medio "
            "de CCP en la ventana de industria, Jita Sell es el precio minimo de venta en Jita y "
            "Jita Buy es el precio maximo de compra en Jita."
        ),
        "build_costs.price_source_esi_average": "Media ESI",
        "build_costs.price_source_jita_sell": "Venta Jita",
        "build_costs.price_source_jita_buy": "Compra Jita",
        "market_stats.mineral_price_comparison": "Comparacion de precios de minerales",
        "market_stats.isotope_and_fuel_block_comparison": "Isotopos y bloques de combustible",
        "market_stats.pill_filter_label": "Filtro de categoría",
        "market_stats.pill_all": "Todos",
        "market_stats.pill_ships": "Naves",
        "market_stats.pill_doctrine_ships": "Naves de doctrina",
        "market_stats.pill_modules": "Módulos",
        "market_stats.pill_materials": "Materiales",
        "build_costs.show_closed_structures_label": "Mostrar estructuras cerradas",
        "build_costs.show_closed_structures_help": "Mostrar estructuras no abiertas al público.",
        "build_costs.recalculate_for_structure": "Recalcule para ver los costos de {structure}.",
        "build_costs.structure_compare_label": "Estructuras",
        "build_costs.structure_compare_placeholder": "Todas las estructuras",
        "build_costs.structure_compare_help": (
            "Selecciona una estructura para comparar el coste de fabricacion. Dejalo vacio para "
            "mostrar todas las estructuras."
        ),
        "build_costs.parameters_changed": (
            "⚠️ Los parametros han cambiado. Pulsa 'Recalcular' para actualizar los resultados."
        ),
        "build_costs.calculate": "Calcular",
        "build_costs.recalculate": "Recalcular",
        "build_costs.calculate_help": "Pulsa para calcular el coste del articulo seleccionado.",
        "build_costs.industry_indexes_last_updated": "Indices industriales actualizados por ultima vez: {timestamp}",
        "build_costs.progress_start": "Obteniendo datos de {total} estructuras...",
        "build_costs.progress_fetching": "Obteniendo {current} de {total} estructuras: {structure}",
        "build_costs.no_results": (
            "No se devolvieron resultados. Probablemente haya un problema con la API externa de "
            "datos industriales. Vuelve a intentarlo mas tarde."
        ),
        "build_costs.header": "Coste de fabricacion de {item_name}",
        "build_costs.summary": (
            "Coste de fabricacion de {item_name} con {runs} runs, {me} ME, {te} TE y "
            "{price_source} como fuente de precios de materiales (type_id: {type_id})"
        ),
        "build_costs.metric_build_cost_per_unit": "Coste por unidad",
        "build_costs.metric_build_cost_per_unit_help": "Basado en la estructura mas barata: {structure}",
        "build_costs.metric_total_build_cost": "Coste total de fabricacion",
        "build_costs.materials_job_cost": "**Materiales:** {materials} ISK | **Coste del job:** {job_cost} ISK",
        "build_costs.market_price_summary": (
            "**Precio en {market_name}:** <span style='color: orange;'>{price} ISK</span> "
            "(beneficio: {profit} ISK | {margin}%)"
        ),
        "build_costs.no_market_price": "No se encontraron datos de precio de {market_name} para este articulo",
        "build_costs.jita_price_summary": (
            "**Precio en Jita:** <span style='color: orange;'>{price} ISK</span> "
            "(beneficio: {profit} ISK | {margin}%)"
        ),
        "build_costs.no_jita_price": "No se encontraron datos de precio de Jita para este articulo",
        "build_costs.super_note": (
            '<span style="font-weight: bold;">Nota:</span> '
            '<span style="color: orange;">Solo se muestran estructuras configuradas para '
            "construccion de supercapitales.</span>"
        ),
        "build_costs.material_breakdown": "Desglose de materiales",
        "build_costs.material_breakdown_for_structure": "Desglose de materiales: {structure}",
        "build_costs.material_breakdown_selector": "Selecciona una estructura para ver el desglose de materiales",
        "build_costs.material_breakdown_selector_help": (
            "Elige una estructura para ver cantidades y costes detallados de materiales."
        ),
        "build_costs.material_breakdown_missing": "No se encontraron datos para la estructura: {structure}",
        "build_costs.material_breakdown_summary": (
            "Coste de materiales de {item}: <span style='color: orange;'>**{cost} ISK**</span> "
            "(*{volume} m3*) - {price_source}"
        ),
        "build_costs.material_breakdown_tip": (
            "💡 **Consejo:** Puedes descargar estos datos como CSV con el icono de descarga (⬇️) "
            "en la esquina superior derecha de la tabla."
        ),
        "build_costs.selected_structure": "Estructura seleccionada",
        "build_costs.empty_subheader": "Herramienta de Costes de Fabricacion de WC Markets",
        "build_costs.empty_description": (
            "Selecciona una categoria, grupo y articulo en la barra lateral para calcular el coste "
            "de fabricacion. El calculo se hace para todas las estructuras de la base de datos y se "
            "ordena por coste total. Tambien puedes comparar con una estructura concreta y revisar "
            "el desglose de materiales."
        ),
        "build_costs.tool_description": """
    - <span style="font-weight: bold; color: orange;">Runs:</span> Numero de runs que quieres calcular.
    - <span style="font-weight: bold; color: orange;">ME:</span> Eficiencia material del plano. (por defecto 0)
    - <span style="font-weight: bold; color: orange;">TE:</span> Eficiencia temporal del plano. (por defecto 0)
    - <span style="font-weight: bold; color: orange;">Fuente de precio de materiales:</span> Fuente de precios usada en los calculos.
        - *Media ESI* - el precio medio de CCP en la ventana de industria.
        - *Venta Jita* - el precio minimo de venta en Jita.
        - *Compra Jita* - el precio maximo de compra en Jita.
    - <span style="font-weight: bold; color: orange;">Estructura:</span> Estructura para comparar el coste. (opcional)
    - <span style="font-weight: bold; color: orange;">Habilidades:</span> Se asume que todas las habilidades estan al nivel 5.
    """,
        "build_costs.no_buildable_items": (
            "No se encontraron articulos fabricables para el grupo {group_name}. Esto puede "
            "indicar que falta una tabla SDE como `industryActivityProducts`. Intenta sincronizar "
            "la base de datos o selecciona otro grupo."
        ),
        "build_costs.load_items_error": "No se pudieron cargar los articulos del grupo: {error}",
        "build_costs.invalid_selected_item": "El articulo seleccionado {item_name} no es fabricable",
        "build_costs.item_not_found": "No se encontro el articulo seleccionado {item_name} en la base de tipos",
        "build_costs.invalid_item": "Articulo invalido: {error}",
        "build_costs.select_valid_item": (
            "El articulo seleccionado {item_name} no es fabricable. Selecciona un articulo valido "
            "en la barra lateral."
        ),
        "build_costs.unknown_type": "Desconocido ({type_id})",
        "build_costs.special_group_sovereignty_hub": "Centro de soberania",
        "build_costs.column_structure": "Estructura",
        "build_costs.column_structure_help": "Nombre de la estructura.",
        "build_costs.column_structure_type": "Tipo",
        "build_costs.column_units": "Unidades",
        "build_costs.column_units_help": "Numero de unidades fabricadas.",
        "build_costs.column_total_cost": "Coste total",
        "build_costs.column_total_cost_help": "Coste total de fabricar esas unidades.",
        "build_costs.column_cost_per_unit": "Coste por unidad",
        "build_costs.column_cost_per_unit_help": "Coste de fabricacion por unidad del articulo.",
        "build_costs.column_material_cost": "Coste de materiales",
        "build_costs.column_material_cost_help": "Coste total de materiales.",
        "build_costs.column_total_job_cost": "Coste total del job",
        "build_costs.column_total_job_cost_help": (
            "Coste total del job, incluidos impuesto de instalacion, recargo SCC e indice del sistema."
        ),
        "build_costs.column_facility_tax": "Impuesto de instalacion",
        "build_costs.column_facility_tax_help": "Coste del impuesto de instalacion.",
        "build_costs.column_scc_surcharge": "Recargo SCC",
        "build_costs.column_scc_surcharge_help": "Coste del recargo SCC.",
        "build_costs.column_system_cost_index": "Indice de coste",
        "build_costs.column_rigs": "Rigs",
        "build_costs.column_rigs_help": "Rigs instalados en la estructura.",
        "build_costs.column_comparison_cost": "Coste comparativo",
        "build_costs.column_comparison_cost_help": "Diferencia frente al coste total de la estructura seleccionada.",
        "build_costs.column_comparison_cost_per_unit": "Coste comparativo por unidad",
        "build_costs.column_comparison_cost_per_unit_help": (
            "Diferencia frente al coste por unidad de la estructura seleccionada."
        ),
        "build_costs.column_material_help": "Nombre del material requerido.",
        "build_costs.column_quantity": "Cantidad",
        "build_costs.column_quantity_help": "Cantidad de material necesaria.",
        "build_costs.column_volume_per_unit": "Volumen/unidad",
        "build_costs.column_volume_per_unit_help": "Volumen por unidad de material (m3).",
        "build_costs.column_total_volume": "Volumen total",
        "build_costs.column_total_volume_help": "Volumen total de este material (m3).",
        "build_costs.column_unit_price": "Precio unitario",
        "build_costs.column_unit_price_help": "Coste por unidad de material (ISK).",
        "build_costs.column_total_cost_materials_help": "Coste total de este material (ISK).",
        "build_costs.column_percent_total": "% del total",
        "build_costs.column_percent_total_help": "Porcentaje del coste total de materiales.",
        "build_costs.data_source_description": (
            "Los costes de fabricación guardados se cargan directamente desde la base de datos del mercado. "
            "Usa la barra lateral para filtrar las filas en caché por categoría, grupo y artículo."
        ),
        "build_costs.quantity_label": "Cantidad",
        "build_costs.quantity_help": "Multiplicador aplicado al coste de fabricación por unidad almacenado.",
        "build_costs.no_cost_data": (
            "No se encontraron filas de costes de fabricación almacenados en esta base de datos de mercado. "
            "Ejecuta la recolección backend de builder_costs y sincroniza la base de datos del mercado; luego recarga esta página."
        ),
        "build_costs.no_cost_data_for_item": (
            "No se encontró una fila de coste de fabricación almacenada para el type_id {type_id}."
        ),
        "build_costs.db_summary": (
            "Datos de fabricación almacenados para {item_name}. Cantidad: {quantity}, ME en caché: {me}, "
            "runs en caché: {runs}, type_id: {type_id}."
        ),
        "build_costs.metric_build_time_per_unit": "Tiempo de fabricación por unidad",
        "build_costs.metric_total_build_time": "Tiempo total de fabricación",
        "build_costs.cost_updated": "Última actualización del coste almacenado: {fetched_at}",
        "build_costs.detail_header": "Coste de fabricación almacenado",
        "build_costs.group_catalog_header": "Costes de fabricación almacenados en {group_name}",
        "build_costs.not_available": "N/D",
        "build_costs.column_build_time_per_unit": "Tiempo / unidad",
        "build_costs.column_total_build_time": "Tiempo total",
        "build_costs.column_cached_me": "ME en caché",
        "build_costs.column_cached_runs": "Runs en caché",
        "build_costs.column_fetched_at": "Obtenido",
    },
    "ja": {
        "pricer.stock.status": "在庫状況",
        "pricer.stock.critical": "深刻な不足",
        "pricer.stock.understocked": "在庫不足",
        "pricer.stock.healthy": "適正",
        "market_stats.thirty_day_market_stats": "30日間の市場統計（クリックで折りたたむ）",
        "dashboard.column_fits": "Fits",
        "dashboard.column_ship_hulls": "船体",
        "dashboard.column_target_pct": "フィット目標 %",
        "doctrine_status.module_filter_banner": "**{module_name}** を使用するフィットを表示中（{fit_count} 件）",
        "nav.back_to_dashboard": "← ダッシュボード",
        "doctrine_status.ship_filter_banner": "**{ship_name}** を表示中（{fit_count} フィット）",
        "doctrine_status.show_all_fits": "✕ すべてのフィットを表示",
        "doctrine_status.module_filter_unavailable": "モジュール ID {module_id} のフィット情報が見つかりません。モジュール フィルターを適用できません。",
        "nav.page.build_costs": "🏗️製造コスト",
        "common.item": "アイテム",
        "common.category": "カテゴリ",
        "common.group": "グループ",
        "pricer.title": "Winter Coalition プライサー",
        "pricer.description": "Jita と {market_name} の市場データでアイテムとフィットを価格評価します。",
        "pricer.input_section": "入力",
        "pricer.input_placeholder": (
            "次のいずれかの形式でアイテムを貼り付けてください:\n\n"
            "EFT フィット:\n"
            "[Hurricane, PVP Fit]\n"
            "Damage Control II\n"
            "1600mm Steel Plates II\n"
            "...\n\n"
            "タブ区切り（アイテムが先）:\n"
            "Tritanium\t10000\n"
            "Pyerite\t5000\n\n"
            "タブ区切り（数量が先）:\n"
            "10000\tTritanium\n"
            "5000\tPyerite"
        ),
        "pricer.input_label": "EFT フィットまたはアイテム一覧を貼り付け:",
        "pricer.price_items": "価格を計算",
        "pricer.fetching_prices": "価格を取得中...",
        "pricer.format_label": "形式",
        "pricer.format_multibuy": "マルチバイ/アイテム一覧",
        "pricer.totals": "合計",
        "pricer.column_icon": "アイコン",
        "pricer.column_icon_help": "アイテムアイコン。",
        "pricer.column_type_id_help": "タイプ ID。",
        "pricer.column_item_help": "アイテム名。",
        "pricer.column_qty": "数量",
        "pricer.column_qty_help": "数量。",
        "pricer.column_slot": "スロット",
        "pricer.column_slot_help": "スロット種別。",
        "pricer.column_local_sell": "{market_name} 売値",
        "pricer.column_local_sell_help": "{market_name} の単位あたり最低売値。",
        "pricer.column_local_sell_volume": "{market_name} 数量",
        "pricer.column_local_sell_volume_help": "{market_name} の売り注文数量。",
        "pricer.column_jita_sell": "Jita 売値",
        "pricer.column_jita_sell_help": "Jita の単位あたり売値。",
        "pricer.column_jita_buy": "Jita 買値",
        "pricer.column_jita_buy_help": "Jita の単位あたり買値。",
        "pricer.column_jita_sell_total": "Jita 売値合計",
        "pricer.column_jita_sell_total_help": "Jita 売値での合計額。",
        "pricer.column_jita_buy_total": "Jita 買値合計",
        "pricer.column_jita_buy_total_help": "Jita 買値での合計額。",
        "pricer.column_local_buy": "{market_name} 買値",
        "pricer.column_local_buy_help": "{market_name} の単位あたり最高買値。",
        "pricer.column_local_sell_total": "{market_name} 売値合計",
        "pricer.column_local_sell_total_help": "{market_name} 売値での合計額。",
        "pricer.column_local_buy_total": "{market_name} 買値合計",
        "pricer.column_local_buy_total_help": "{market_name} 買値での合計額。",
        "pricer.column_volume": "体積 (m³)",
        "pricer.column_volume_help": "単位あたりの体積 (m³)。",
        "pricer.column_total_volume": "総体積 (m³)",
        "pricer.column_total_volume_help": "総体積（数量 × 体積）。",
        "pricer.column_category_help": "アイテムのカテゴリ。",
        "pricer.column_avg_daily_volume": "日平均",
        "pricer.column_avg_daily_volume_help": "日次平均取引数量（30日）。",
        "pricer.column_days_of_stock": "在庫日数",
        "pricer.column_days_of_stock_help": "平均販売量に基づく残り在庫日数。",
        "pricer.column_is_doctrine_help": "ドクトリンフィットで使われているアイテム。",
        "pricer.column_doctrine_ships_help": "このアイテムを使うドクトリン艦。",
        "pricer.metric_local_sell_help": "{market_name} 売値による合計額。",
        "pricer.metric_local_buy_help": "{market_name} 買値による合計額。",
        "pricer.metric_jita_sell_help": "Jita 売値による合計額。",
        "pricer.metric_jita_buy_help": "Jita 買値による合計額。",
        "pricer.total_volume_label": "総体積",
        "pricer.items": "アイテム",
        "pricer.display": "表示",
        "pricer.display_item_prices": "単価",
        "pricer.display_total_prices": "合計",
        "pricer.display_help": "単価と合計を切り替えます。",
        "pricer.show_jita_prices": "Jita 価格を表示",
        "pricer.show_stock_metrics": "在庫指標を表示",
        "pricer.show_stock_metrics_help": "日次平均取引量と在庫日数を表示。",
        "pricer.highlight_doctrine_items": "ドクトリンアイテムを強調",
        "pricer.highlight_doctrine_items_help": "ドクトリンフィットで使うアイテムを強調表示。",
        "pricer.show_targets": "ドクトリン目標を表示",
        "pricer.show_targets_help": "各アイテムのドクトリン目標数と、その目標に対するローカル在庫の割合を表示。",
        "pricer.column_target": "目標",
        "pricer.column_target_help": "このアイテムのドクトリン目標：使用するフィット全体での MAX(フィットあたりの数量 × フィット目標)。このマーケットのドクトリンフィットで使われていない場合は空欄。",
        "pricer.column_pct_of_target": "目標達成率",
        "pricer.column_pct_of_target_help": "ドクトリン目標に対するローカル在庫の割合。",
        "pricer.filter.label": "フィルター",
        "pricer.filter.below_target": "目標未満",
        "pricer.filter.above_jita": "Jita 価格の {pct}% 超",
        "pricer.filter.no_matches": "選択したフィルターに一致するアイテムはありません。",
        "pricer.targets_unavailable": "ドクトリン目標を読み込めませんでした。目標の列と「目標未満」フィルターは非表示です。",
        "pricer.issues": "問題",
        "pricer.unpriced_items": "⚠️ {count} 件のアイテムを価格評価できませんでした",
        # Janice-style appraisal card layout
        "pricer.appraisal.title": "見積もり - {fit_name} @ {market_name}",
        "pricer.appraisal.title_empty": "新規見積もり — EFT フィットまたはアイテム一覧を貼り付け",
        "pricer.appraisal.label_created": "作成",
        "pricer.appraisal.label_priced_at": "評価市場",
        "pricer.appraisal.label_volume": "体積",
        "pricer.appraisal.label_buy": "買い",
        "pricer.appraisal.label_split": "混合",
        "pricer.appraisal.label_sell": "売り",
        "pricer.appraisal.fit_name_default": "マルチバイ",
        "pricer.appraisal.action_download": "📥 CSV をダウンロード",
        "pricer.appraisal.action_reset": "🔄 リセット",
        # Fit Availability
        "pricer.fits.section_header": "フィット可能数",
        "pricer.fits.headline_unit": "件のフィット",
        "pricer.fits.headline_zero_label": "現在の在庫で組めるフィットはありません",
        "pricer.fits.metric_items_in_fit": "フィット内アイテム数",
        "pricer.fits.metric_bottleneck": "ボトルネック アイテム",
        "pricer.fits.metric_total_isk": "ローカル売値合計コスト",
        "pricer.fits.toggle_equivalents": "派閥同等モジュールを合算",
        "pricer.fits.toggle_equivalents_help": (
            "派閥同等モジュール（例: すべての Heavy Pulse Laser II バリアント）の在庫を合算します。"
        ),
        "pricer.fits.equivalents_unavailable": (
            "同等モジュール検索が利用できないため、生在庫を使用します。"
        ),
        "pricer.fits.bottleneck_caption": (
            "ボトルネック: {name} — 在庫 {stock}、フィットあたり必要数 {required}。"
        ),
        "pricer.fits.callout_zero": "フィットを組めません。制約アイテム:",
        "pricer.fits.callout_low": "{count} 件のフィットしか組めません。制約アイテム:",
        "pricer.fits.callout_more": "+ さらに {count} 件",
        "pricer.fits.column_required": "1フィット",
        "pricer.fits.column_in_stock": "在庫",
        "pricer.fits.column_fits_possible": "フィット",
        "pricer.fits.column_status": "ステータス",
        "pricer.fits.column_equivalents": "🔄",
        "pricer.fits.column_equivalents_help": "在庫に派閥同等モジュールを含みます。",
        "pricer.fits.total_isk_partial": "（部分: {count} 件価格不明）",
        "pricer.fits.total_isk_partial_plural": "（部分: {count} 件価格不明）",
        "pricer.fits.stock_unknown_warning": (
            "{count} 件のアイテムは在庫不明（ローカル市場データなし）。フィット可能数が過小評価される可能性があります。"
        ),
        "pricer.fits.stock_unknown_warning_plural": (
            "{count} 件のアイテムは在庫不明（ローカル市場データなし）。フィット可能数が過小評価される可能性があります。"
        ),
        "pricer.jita_provider_failed": (
            "{count} 件のアイテムで Jita 価格を取得できませんでした。Jita 列は 0 と表示されます。"
        ),
        "pricer.error_processing": (
            "価格評価に失敗しました。入力形式を確認して再試行してください。"
            "詳細はアプリケーションログを参照してください。"
        ),
        "build_costs.title": "製造コスト",
        "build_costs.category_label": "カテゴリ",
        "build_costs.category_help": "製造コストを確認するカテゴリを選択します。",
        "build_costs.group_label": "グループ",
        "build_costs.item_label": "アイテム",
        "build_costs.quantity_label": "数量",
        "build_costs.quantity_help": "保存済みの単位あたり製造コストに適用する倍率です。",
        "build_costs.header": "{item_name} の製造コスト",
        "build_costs.metric_build_cost_per_unit": "単位あたり製造コスト",
        "build_costs.metric_total_build_cost": "総製造コスト",
        "build_costs.market_price_summary": (
            "**{market_name} 価格:** <span style='color: orange;'>{price} ISK</span> "
            "(利益: {profit} ISK | {margin}%)"
        ),
        "build_costs.no_market_price": "このアイテムの {market_name} 価格データはありません",
        "build_costs.jita_price_summary": (
            "**Jita 価格:** <span style='color: orange;'>{price} ISK</span> "
            "(利益: {profit} ISK | {margin}%)"
        ),
        "build_costs.no_jita_price": "このアイテムの Jita 価格データはありません",
        "build_costs.data_source_description": (
            "保存済みの製造コストは市場データベースから直接読み込まれます。"
            "サイドバーでカテゴリ、グループ、アイテムごとにキャッシュ済み行を絞り込めます。"
        ),
        "build_costs.no_cost_data": (
            "この市場データベースには保存済みの製造コスト行がありません。"
            "バックエンドの builder_costs 収集ジョブを実行して市場 DB を同期し、このページを再読み込みしてください。"
        ),
        "build_costs.no_cost_data_for_item": (
            "type_id {type_id} に対する保存済みの製造コスト行が見つかりません。"
        ),
        "build_costs.db_summary": (
            "{item_name} の保存済み製造データです。数量: {quantity}、キャッシュ済み ME: {me}、"
            "キャッシュ済み runs: {runs}、type_id: {type_id}。"
        ),
        "build_costs.metric_build_time_per_unit": "単位あたり製造時間",
        "build_costs.metric_total_build_time": "総製造時間",
        "build_costs.cost_updated": "保存済み製造コストの最終更新: {fetched_at}",
        "build_costs.detail_header": "保存済み製造コスト",
        "build_costs.group_catalog_header": "{group_name} の保存済み製造コスト",
        "build_costs.not_available": "N/A",
        "build_costs.column_quantity": "数量",
        "build_costs.column_cost_per_unit": "単位あたりコスト",
        "build_costs.column_total_cost": "総コスト",
        "build_costs.column_build_time_per_unit": "製造時間 / 単位",
        "build_costs.column_total_build_time": "総製造時間",
        "build_costs.column_cached_me": "キャッシュ済み ME",
        "build_costs.column_cached_runs": "キャッシュ済み Runs",
        "build_costs.column_fetched_at": "取得時刻",
        "market_stats.pill_filter_label": "カテゴリフィルター",
        "market_stats.pill_all": "すべて",
        "market_stats.pill_ships": "艦船",
        "market_stats.pill_doctrine_ships": "ドクトリン艦船",
        "market_stats.pill_modules": "モジュール",
        "market_stats.pill_materials": "素材",
    },
    "ko": {
        "pricer.stock.status": "재고 상태",
        "pricer.stock.critical": "심각한 부족",
        "pricer.stock.understocked": "재고 부족",
        "pricer.stock.healthy": "적정",
        "market_stats.thirty_day_market_stats": "30일 시장 통계 (클릭하여 접기)",
        "dashboard.column_fits": "Fits",
        "dashboard.column_ship_hulls": "선체",
        "dashboard.column_target_pct": "핏 목표 %",
        "doctrine_status.module_filter_banner": "**{module_name}**을(를) 사용하는 핏 표시 중 ({fit_count}개)",
        "nav.back_to_dashboard": "← 대시보드",
        "doctrine_status.ship_filter_banner": "**{ship_name}** 표시 중 ({fit_count} 피팅)",
        "doctrine_status.show_all_fits": "✕ 모든 피팅 표시",
        "doctrine_status.module_filter_unavailable": "모듈 ID {module_id}의 핏 정보를 찾을 수 없어 모듈 필터를 적용할 수 없습니다.",
        "nav.page.build_costs": "🏗️생산 비용",
        "common.item": "아이템",
        "common.category": "카테고리",
        "common.group": "그룹",
        "pricer.title": "Winter Coalition 가격 평가기",
        "pricer.description": "Jita 및 {market_name} 시장 데이터를 사용해 아이템과 핏을 평가합니다.",
        "pricer.input_section": "입력",
        "pricer.input_placeholder": (
            "다음 형식 중 하나로 아이템을 붙여넣으세요:\n\n"
            "EFT 핏:\n"
            "[Hurricane, PVP Fit]\n"
            "Damage Control II\n"
            "1600mm Steel Plates II\n"
            "...\n\n"
            "탭 구분 (아이템 먼저):\n"
            "Tritanium\t10000\n"
            "Pyerite\t5000\n\n"
            "탭 구분 (수량 먼저):\n"
            "10000\tTritanium\n"
            "5000\tPyerite"
        ),
        "pricer.input_label": "EFT 핏 또는 아이템 목록 붙여넣기:",
        "pricer.price_items": "가격 평가",
        "pricer.fetching_prices": "가격을 가져오는 중...",
        "pricer.format_label": "형식",
        "pricer.format_multibuy": "멀티바이/아이템 목록",
        "pricer.totals": "합계",
        "pricer.column_icon": "아이콘",
        "pricer.column_icon_help": "아이템 아이콘.",
        "pricer.column_type_id_help": "타입 ID.",
        "pricer.column_item_help": "아이템 이름.",
        "pricer.column_qty": "수량",
        "pricer.column_qty_help": "수량.",
        "pricer.column_slot": "슬롯",
        "pricer.column_slot_help": "슬롯 유형.",
        "pricer.column_local_sell": "{market_name} 판매",
        "pricer.column_local_sell_help": "{market_name}의 단위당 최저 판매가.",
        "pricer.column_local_sell_volume": "{market_name} 물량",
        "pricer.column_local_sell_volume_help": "{market_name}의 판매 물량.",
        "pricer.column_jita_sell": "Jita 판매",
        "pricer.column_jita_sell_help": "Jita 단위당 판매가.",
        "pricer.column_jita_buy": "Jita 구매",
        "pricer.column_jita_buy_help": "Jita 단위당 구매가.",
        "pricer.column_jita_sell_total": "Jita 판매 합계",
        "pricer.column_jita_sell_total_help": "Jita 판매가 기준 총액.",
        "pricer.column_jita_buy_total": "Jita 구매 합계",
        "pricer.column_jita_buy_total_help": "Jita 구매가 기준 총액.",
        "pricer.column_local_buy": "{market_name} 구매",
        "pricer.column_local_buy_help": "{market_name}의 단위당 최고 구매가.",
        "pricer.column_local_sell_total": "{market_name} 판매 합계",
        "pricer.column_local_sell_total_help": "{market_name} 판매가 기준 총액.",
        "pricer.column_local_buy_total": "{market_name} 구매 합계",
        "pricer.column_local_buy_total_help": "{market_name} 구매가 기준 총액.",
        "pricer.column_volume": "체적 (m³)",
        "pricer.column_volume_help": "단위당 체적 (m³).",
        "pricer.column_total_volume": "총 체적 (m³)",
        "pricer.column_total_volume_help": "총 체적 (수량 × 체적).",
        "pricer.column_category_help": "아이템 카테고리.",
        "pricer.column_avg_daily_volume": "일평균",
        "pricer.column_avg_daily_volume_help": "30일 일평균 거래량.",
        "pricer.column_days_of_stock": "재고 일수",
        "pricer.column_days_of_stock_help": "평균 판매량 기준 남은 재고 일수.",
        "pricer.column_is_doctrine_help": "독트린 핏에서 사용되는 아이템.",
        "pricer.column_doctrine_ships_help": "이 아이템을 사용하는 독트린 함선.",
        "pricer.metric_local_sell_help": "{market_name} 판매가 기준 총액.",
        "pricer.metric_local_buy_help": "{market_name} 구매가 기준 총액.",
        "pricer.metric_jita_sell_help": "Jita 판매가 기준 총액.",
        "pricer.metric_jita_buy_help": "Jita 구매가 기준 총액.",
        "pricer.total_volume_label": "총 체적",
        "pricer.items": "아이템",
        "pricer.display": "표시",
        "pricer.display_item_prices": "단가",
        "pricer.display_total_prices": "총가",
        "pricer.display_help": "단가와 총가 사이 전환.",
        "pricer.show_jita_prices": "Jita 가격 표시",
        "pricer.show_stock_metrics": "재고 지표 표시",
        "pricer.show_stock_metrics_help": "일평균 거래량과 재고 일수를 표시합니다.",
        "pricer.highlight_doctrine_items": "독트린 아이템 강조",
        "pricer.highlight_doctrine_items_help": "독트린 핏에 사용되는 아이템을 강조합니다.",
        "pricer.show_targets": "독트린 목표 표시",
        "pricer.show_targets_help": "각 아이템의 독트린 목표 수량과 해당 목표 대비 로컬 재고 비율을 표시합니다.",
        "pricer.column_target": "목표",
        "pricer.column_target_help": "이 아이템의 독트린 목표: 아이템을 사용하는 핏 전체에서 MAX(핏당 수량 × 핏 목표). 이 마켓의 독트린 핏에서 사용하지 않으면 비어 있습니다.",
        "pricer.column_pct_of_target": "목표 대비 %",
        "pricer.column_pct_of_target_help": "독트린 목표 대비 로컬 재고 비율.",
        "pricer.filter.label": "필터",
        "pricer.filter.below_target": "목표 미만",
        "pricer.filter.above_jita": "Jita 가격의 {pct}% 초과",
        "pricer.filter.no_matches": "선택한 필터와 일치하는 아이템이 없습니다.",
        "pricer.targets_unavailable": "독트린 목표를 불러오지 못했습니다. 목표 열과 '목표 미만' 필터가 숨겨집니다.",
        "pricer.issues": "문제",
        "pricer.unpriced_items": "⚠️ {count}개 아이템을 평가할 수 없습니다",
        # Janice-style appraisal card layout
        "pricer.appraisal.title": "감정 - {fit_name} @ {market_name}",
        "pricer.appraisal.title_empty": "새 감정 — EFT 핏 또는 아이템 목록을 붙여넣으세요",
        "pricer.appraisal.label_created": "생성",
        "pricer.appraisal.label_priced_at": "평가 시장",
        "pricer.appraisal.label_volume": "체적",
        "pricer.appraisal.label_buy": "구매",
        "pricer.appraisal.label_split": "혼합",
        "pricer.appraisal.label_sell": "판매",
        "pricer.appraisal.fit_name_default": "멀티바이",
        "pricer.appraisal.action_download": "📥 CSV 다운로드",
        "pricer.appraisal.action_reset": "🔄 초기화",
        # Fit Availability
        "pricer.fits.section_header": "핏 가용성",
        "pricer.fits.headline_unit": "개 핏 가능",
        "pricer.fits.headline_zero_label": "현재 재고로 만들 수 있는 핏이 없습니다",
        "pricer.fits.metric_items_in_fit": "핏 내 아이템",
        "pricer.fits.metric_bottleneck": "병목 아이템",
        "pricer.fits.metric_total_isk": "로컬 판매가 총비용",
        "pricer.fits.toggle_equivalents": "팩션 호환 모듈 합산",
        "pricer.fits.toggle_equivalents_help": (
            "팩션 호환 모듈(예: 모든 Heavy Pulse Laser II 변형) 재고를 합산합니다."
        ),
        "pricer.fits.equivalents_unavailable": (
            "호환 모듈 조회를 사용할 수 없어 원시 재고를 사용합니다."
        ),
        "pricer.fits.bottleneck_caption": (
            "병목: {name} — 보유 {stock}, 핏당 필요 {required}."
        ),
        "pricer.fits.callout_zero": "사용 가능한 핏이 없습니다. 제약 아이템:",
        "pricer.fits.callout_low": "{count}개 핏만 가능합니다. 제약 아이템:",
        "pricer.fits.callout_more": "+ {count}개 더",
        "pricer.fits.column_required": "핏당",
        "pricer.fits.column_in_stock": "재고",
        "pricer.fits.column_fits_possible": "가능 핏",
        "pricer.fits.column_status": "상태",
        "pricer.fits.column_equivalents": "🔄",
        "pricer.fits.column_equivalents_help": "재고에 팩션 호환 모듈이 포함됩니다.",
        "pricer.fits.total_isk_partial": "(부분: {count}개 아이템 가격 미정)",
        "pricer.fits.total_isk_partial_plural": "(부분: {count}개 아이템 가격 미정)",
        "pricer.fits.stock_unknown_warning": (
            "{count}개 아이템의 재고가 알 수 없음(로컬 시장 데이터 없음)이며, 가능 핏 수가 과소 표시될 수 있습니다."
        ),
        "pricer.fits.stock_unknown_warning_plural": (
            "{count}개 아이템의 재고가 알 수 없음(로컬 시장 데이터 없음)이며, 가능 핏 수가 과소 표시될 수 있습니다."
        ),
        "pricer.jita_provider_failed": (
            "{count}개 아이템의 Jita 가격을 가져올 수 없습니다. 해당 Jita 열은 0으로 표시됩니다."
        ),
        "pricer.error_processing": (
            "가격 평가에 실패했습니다. 입력 형식을 확인하고 다시 시도하세요. "
            "자세한 내용은 애플리케이션 로그를 확인하세요."
        ),
        "build_costs.title": "생산 비용",
        "build_costs.category_label": "카테고리",
        "build_costs.category_help": "생산 비용을 확인할 카테고리를 선택하세요.",
        "build_costs.group_label": "그룹",
        "build_costs.item_label": "아이템",
        "build_costs.quantity_label": "수량",
        "build_costs.quantity_help": "저장된 단위당 생산 비용에 적용할 배수입니다.",
        "build_costs.header": "{item_name} 생산 비용",
        "build_costs.metric_build_cost_per_unit": "단위당 생산 비용",
        "build_costs.metric_total_build_cost": "총 생산 비용",
        "build_costs.market_price_summary": (
            "**{market_name} 가격:** <span style='color: orange;'>{price} ISK</span> "
            "(이익: {profit} ISK | {margin}%)"
        ),
        "build_costs.no_market_price": "이 아이템에 대한 {market_name} 가격 데이터가 없습니다",
        "build_costs.jita_price_summary": (
            "**Jita 가격:** <span style='color: orange;'>{price} ISK</span> "
            "(이익: {profit} ISK | {margin}%)"
        ),
        "build_costs.no_jita_price": "이 아이템에 대한 Jita 가격 데이터가 없습니다",
        "build_costs.data_source_description": (
            "저장된 생산 비용은 시장 데이터베이스에서 직접 불러옵니다. "
            "사이드바에서 카테고리, 그룹, 아이템별로 캐시된 행을 필터링하세요."
        ),
        "build_costs.no_cost_data": (
            "이 시장 데이터베이스에서 저장된 생산 비용 행을 찾을 수 없습니다. "
            "백엔드 builder_costs 수집 작업을 실행하고 시장 DB를 동기화한 뒤 이 페이지를 다시 불러오세요."
        ),
        "build_costs.no_cost_data_for_item": (
            "type_id {type_id}에 대한 저장된 생산 비용 행이 없습니다."
        ),
        "build_costs.db_summary": (
            "{item_name}의 저장된 생산 데이터입니다. 수량: {quantity}, 캐시된 ME: {me}, "
            "캐시된 runs: {runs}, type_id: {type_id}."
        ),
        "build_costs.metric_build_time_per_unit": "단위당 생산 시간",
        "build_costs.metric_total_build_time": "총 생산 시간",
        "build_costs.cost_updated": "저장된 생산 비용 마지막 업데이트: {fetched_at}",
        "build_costs.detail_header": "저장된 생산 비용",
        "build_costs.group_catalog_header": "{group_name}의 저장된 생산 비용",
        "build_costs.not_available": "N/A",
        "build_costs.column_quantity": "수량",
        "build_costs.column_cost_per_unit": "단가",
        "build_costs.column_total_cost": "총 비용",
        "build_costs.column_build_time_per_unit": "생산 시간 / 단위",
        "build_costs.column_total_build_time": "총 생산 시간",
        "build_costs.column_cached_me": "캐시된 ME",
        "build_costs.column_cached_runs": "캐시된 Runs",
        "build_costs.column_fetched_at": "가져온 시각",
        "market_stats.pill_filter_label": "카테고리 필터",
        "market_stats.pill_all": "전체",
        "market_stats.pill_ships": "함선",
        "market_stats.pill_doctrine_ships": "독트린 함선",
        "market_stats.pill_modules": "모듈",
        "market_stats.pill_materials": "재료",
    },
}


def get_language_options() -> list[str]:
    """Return supported language codes."""
    return list(LANGUAGE_OPTIONS.keys())


def get_language_label(language_code: str) -> str:
    """Return the short label for a language code."""
    return LANGUAGE_OPTIONS.get(language_code, LANGUAGE_OPTIONS[DEFAULT_LANGUAGE])


def translate_text(language_code: str, key: str, **kwargs) -> str:
    """Translate a UI string with English fallback.

    Raises no exceptions — a typo in any translation template
    falls back to the English template, then to the raw key.
    """
    language_map = TRANSLATIONS.get(language_code, {})
    template = language_map.get(key)
    if template is None:
        template = TRANSLATIONS[DEFAULT_LANGUAGE].get(key)
    if template is None:
        template = key
    try:
        return template.format(**kwargs)
    except (KeyError, IndexError):
        import logging

        logging.getLogger(__name__).debug(
            "Translation format error for key=%r lang=%s, falling back to English",
            key,
            language_code,
        )
        en_template = TRANSLATIONS[DEFAULT_LANGUAGE].get(key, key)
        try:
            return en_template.format(**kwargs)
        except (KeyError, IndexError):
            return key
