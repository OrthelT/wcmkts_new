"""
Doctrine Hit List Page

Lists every item used by the active hub's doctrine fits with the quantity
needed to reach its doctrine target and the quantity needed to hold a number
of days of sales, plus a paste-ready shopping list.

Uses HitListService for all data operations.
"""

import pandas as pd
import streamlit as st

from domain.converters import get_image_url
from logging_config import setup_logging
from pages.components.db_refresh import ensure_active_market_fresh
from pages.components.header import render_page_title
from pages.components.layout import render_legal_notice
from services.hit_list_service import (
    BASIS_COLUMNS,
    HitListUnavailable,
    build_fit_breakdown,
    get_hit_list_service,
    group_ships_by_item,
    with_buy_quantities,
)
from settings_service import SettingsService
from state import get_active_language
from ui.column_definitions import get_hit_list_column_config, get_hit_list_fit_column_config
from ui.i18n import translate_text
from ui.market_selector import render_market_selector
from ui.stock_target import StockBands, stock_bands_help, stock_target_band
from ui.sync_display import display_sync_status

logger = setup_logging(__name__, log_file="hit_list.log")

_settings = SettingsService()
# The Pricer's stock bands: one definition of "critical" and "understocked"
# for stock as a percent of doctrine target.
STOCK_BANDS = StockBands(
    *_settings.pricer_stock_bands,
    colors=_settings.pricer_stock_colors,
    icons=_settings.pricer_stock_icons,
)
COVERAGE_DAY_OPTIONS, DEFAULT_COVERAGE_DAYS = _settings.hit_list_coverage_days

# "Show" filter -> the need column that must be above zero. "all" keeps every row.
SHOW_COLUMNS = {"needs": "need_max", "target": "need_target", "coverage": "need_coverage"}
# "Source" filter -> the is_buildable value it keeps. "all" keeps every row.
SOURCE_FLAGS = {"buildable": True, "faction_meta": False}

TABLE_COLUMNS = [
    "icon",
    "type_name",
    "status",
    "stock",
    "target_qty",
    "target_pct",
    "days_remaining",
    "need_target",
    "need_coverage",
    "buy_qty",
    "ships",
]
COVERAGE_COLUMNS = ["days_remaining", "need_coverage"]
BREAKDOWN_COLUMNS = [
    "type_name",
    "ship_icon",
    "ship_name",
    "fit_name",
    "doctrines",
    "fit_qty",
    "fits_supplied",
    "cover_pct",
]
EXPORT_CSV_COLUMNS = [
    "type_id",
    "type_name",
    "buy_qty",
    "stock",
    "target_qty",
    "need_target",
    "days_remaining",
    "need_coverage",
    "ships",
]


# =============================================================================
# Pure helpers
# =============================================================================

def filter_items(items: pd.DataFrame, categories: list[str], search_text: str,
                 source: str = "all", item_ids: list[int] | None = None,
                 urgency: str = "all") -> pd.DataFrame:
    """Intersect exact item picks with category, source, urgency and name filters.

    An item with no is_buildable flag is in neither source: only "all" keeps it.
    """
    if item_ids:
        items = items[items["type_id"].isin(item_ids)]
    buildable = SOURCE_FLAGS.get(source)
    if buildable is not None:
        items = items[items["is_buildable"].eq(buildable).fillna(False)]
    if categories:
        items = items[items["category_name"].isin(categories)]
    if search_text:
        items = items[
            items["type_name"].str.contains(search_text, case=False, na=False, regex=False)
        ]
    if urgency != "all":
        bands = items["target_pct"].map(lambda pct: stock_target_band(pct, STOCK_BANDS))
        items = items[bands == urgency]
    return items


def apply_show_filter(items: pd.DataFrame, show: str) -> pd.DataFrame:
    """Keep items with a need of the chosen kind; "all" keeps every item."""
    column = SHOW_COLUMNS.get(show)
    if column is None:
        return items
    return items[items[column].fillna(0) > 0]


def build_shopping_list(items: pd.DataFrame) -> pd.DataFrame:
    """Export only positive quantities from the preview."""
    return items[items["buy_qty"] > 0]


def _ship_labels(fits: pd.DataFrame) -> pd.Series:
    """Append the complete fit count, leaving unknown availability unlabelled."""
    counts = fits["fits_available"].astype("string")
    return fits["ship_name"] + (" (" + counts + ")").fillna("")


def _ships_by_item(fits: pd.DataFrame) -> dict[int, list[str]]:
    """Keep distinct counts for the same hull, largest requirement first."""
    usage = fits[["type_id", "required_qty"]].assign(ship_name=_ship_labels(fits))
    return group_ships_by_item(usage.sort_values("required_qty", ascending=False, kind="stable"))


def build_multibuy(shopping: pd.DataFrame) -> str:
    """``type_name<TAB>buy_qty`` per line: paste-ready for EVE Multibuy."""
    return "\n".join(
        f"{name}\t{quantity}"
        for name, quantity in zip(shopping["type_name"], shopping["buy_qty"])
    )


def build_export_csv(shopping: pd.DataFrame, sales_known: bool) -> str:
    """CSV of the shopping list; the coverage columns are left out when unknown."""
    columns = [
        column for column in EXPORT_CSV_COLUMNS
        if sales_known or column not in COVERAGE_COLUMNS
    ]
    export = shopping[columns].copy()
    export["ships"] = export["ships"].map("; ".join)
    return export.to_csv(index=False)


def _status_icons(target_pct: pd.Series) -> pd.Series:
    """Stock-band icon per row; blank when the percent is unknown."""
    return target_pct.map(
        lambda pct: STOCK_BANDS.icons.get(stock_target_band(pct, STOCK_BANDS), "")
    )


def _blank_zero(values: pd.Series) -> pd.Series:
    """Show a need of zero as an empty cell so real needs stand out."""
    values = values.astype("Int64")
    return values.mask(values == 0)


# =============================================================================
# Rendering
# =============================================================================

def _render_scope_filters(requirements: pd.DataFrame, fit_doctrines: pd.DataFrame, lang: str):
    """Render scope filters and reserve a slot for the localized items in scope."""
    doctrine_labels = (
        fit_doctrines.drop_duplicates("doctrine_id")
        .set_index("doctrine_id")["doctrine_label"]
        .sort_values(key=lambda labels: labels.str.lower())
    )
    col_doctrine, col_fit, col_items, col_search = st.columns([3, 4, 4, 3])

    doctrine_id = col_doctrine.selectbox(
        translate_text(lang, "hit_list.filter_doctrine"),
        options=doctrine_labels.index.tolist(),
        index=None,
        format_func=doctrine_labels.get,
        placeholder=translate_text(lang, "hit_list.filter_doctrine_all"),
        key="hit_list_doctrine_id",
    )

    fits = requirements.drop_duplicates("fit_id")[["fit_id", "ship_name", "fit_name"]]
    if doctrine_id is not None:
        doctrine_fit_ids = fit_doctrines.loc[
            fit_doctrines["doctrine_id"] == doctrine_id, "fit_id"
        ]
        fits = fits[fits["fit_id"].isin(doctrine_fit_ids)]
    fit_labels = (
        (fits["ship_name"] + " · " + fits["fit_name"])
        .set_axis(fits["fit_id"])
        .sort_values(key=lambda labels: labels.str.lower())
    )

    fit_id = col_fit.selectbox(
        translate_text(lang, "hit_list.filter_fit"),
        options=fit_labels.index.tolist(),
        index=None,
        format_func=fit_labels.get,
        placeholder=translate_text(lang, "hit_list.filter_fit_all"),
        key="hit_list_fit_id",
    )

    search_text = col_search.text_input(
        translate_text(lang, "hit_list.filter_search"),
        placeholder=translate_text(lang, "hit_list.filter_search_placeholder"),
        key="hit_list_search",
    )

    if fit_id is not None:
        return [fit_id], search_text, col_items
    if doctrine_id is not None:
        return fit_labels.index.tolist(), search_text, col_items
    return None, search_text, col_items


def _render_metrics(items: pd.DataFrame, sales_known: bool, days: str, lang: str) -> None:
    """Counts for the items in view, before the "Show" filter narrows the table."""
    metrics = [
        ("metric_items", len(items)),
        ("metric_below_target", int((items["need_target"] > 0).sum())),
        (
            "metric_under_coverage",
            int((items["need_coverage"] > 0).sum()) if sales_known else None,
        ),
        ("metric_out_of_stock", int((items["stock"] == 0).sum())),
    ]
    for column, (key, value) in zip(st.columns(len(metrics)), metrics):
        column.metric(
            translate_text(lang, f"hit_list.{key}", days=days),
            value,
            help=translate_text(lang, f"hit_list.{key}_help", days=days),
            border=True,
        )


def _clear_item_filters() -> None:
    """Keep the market, fit scope, days of cover and quantity basis."""
    st.session_state.update(
        hit_list_item_ids=[],
        hit_list_search="",
        hit_list_categories=[],
        hit_list_source="all",
        hit_list_urgency="all",
        hit_list_show="all",
    )


def _render_basis(days: str, lang: str) -> str:
    return st.segmented_control(
        translate_text(lang, "hit_list.shopping_basis"),
        options=list(BASIS_COLUMNS),
        default="max",
        required=True,
        format_func=lambda key: translate_text(lang, f"hit_list.basis_{key}", days=days),
        help=translate_text(lang, "hit_list.shopping_basis_help"),
        key="hit_list_basis",
    )


def _render_items_table(view: pd.DataFrame, fits: pd.DataFrame, coverage_days: int,
                        sales_known: bool, lang: str) -> list[int]:
    """Render the items table. Returns the positions of the selected rows."""
    table = view.assign(
        ships=view["type_id"].map(_ships_by_item(fits)),
        buy_qty=_blank_zero(view["buy_qty"]),
        icon=view["type_id"].map(get_image_url),
        status=_status_icons(view["target_pct"]),
        need_target=_blank_zero(view["need_target"]),
        need_coverage=_blank_zero(view["need_coverage"]),
    )
    columns = [c for c in TABLE_COLUMNS if sales_known or c not in COVERAGE_COLUMNS]
    # Translucent fills preserve the theme's text contrast and row selection.
    needs = ["need_target", "need_coverage"] if sales_known else ["need_target"]
    styled = table.style.set_properties(
        subset=needs, **{"background-color": "rgba(68, 153, 232, 0.13)"}
    ).set_properties(
        subset=["buy_qty"],
        **{"background-color": "rgba(68, 153, 232, 0.25)", "font-weight": "bold"},
    )

    event = st.dataframe(
        styled,
        column_order=columns,
        column_config=get_hit_list_column_config(
            lang, coverage_days, stock_bands_help(STOCK_BANDS)
        ),
        hide_index=True,
        height="content" if len(view) <= 12 else 460,
        placeholder="",
        on_select="rerun",
        selection_mode="multi-row",
        # Selections are row positions. Keying on the rows shown drops a
        # selection when a filter changes which rows those positions mean.
        key=f"hit_list_table_{hash(tuple(view['type_id']))}",
    )
    return event.selection.rows


def _render_shopping_list(items: pd.DataFrame, selected_count: int,
                          sales_known: bool, lang: str) -> None:
    """Multibuy block and CSV download for the given rows."""
    with st.container(border=True):
        col_controls, col_code = st.columns([0.36, 0.64], gap="medium")
        with col_controls:
            st.subheader(translate_text(lang, "hit_list.shopping_header"))
            shopping = build_shopping_list(items)
            if shopping.empty:
                st.info(translate_text(lang, "hit_list.shopping_empty"))
                return

            scope_key = "shopping_scope_selected" if selected_count else "shopping_scope_all"
            st.caption(
                translate_text(lang, f"hit_list.{scope_key}", count=len(shopping))
                + " "
                + translate_text(lang, "hit_list.shopping_hint")
            )
            st.download_button(
                translate_text(lang, "doctrine_report.download_csv"),
                data=build_export_csv(shopping, sales_known),
                file_name="doctrine_hit_list.csv",
                mime="text/csv",
                on_click="ignore",
            )
        col_code.code(
            build_multibuy(shopping), language=None, height="content" if len(shopping) <= 8 else 250
        )


def _render_fit_breakdown(selected: pd.DataFrame, fits: pd.DataFrame,
                          fit_doctrines: pd.DataFrame, lang: str) -> None:
    """Every fit that uses the selected items."""
    with st.container(border=True):
        st.subheader(translate_text(lang, "hit_list.breakdown_header"))
        if selected.empty:
            st.caption(translate_text(lang, "hit_list.breakdown_hint"))
            return

        breakdown = build_fit_breakdown(fits, selected, fit_doctrines)
        breakdown["ship_name"] = _ship_labels(breakdown)
        breakdown["ship_icon"] = breakdown["ship_id"].map(get_image_url)
        st.dataframe(
            breakdown,
            column_order=BREAKDOWN_COLUMNS,
            column_config=get_hit_list_fit_column_config(lang),
            hide_index=True,
            height="content" if len(breakdown) <= 12 else 470,
            placeholder="",
        )


def main():
    lang = get_active_language()
    market = render_market_selector()

    if not ensure_active_market_fresh(market.database_alias):
        st.error(
            f"Database for **{market.name}** is not available. "
            "Check Turso credentials and network connectivity."
        )
        st.stop()

    render_page_title(
        translate_text(lang, "hit_list.title", market_name=market.name),
        subtitle=translate_text(lang, "hit_list.description"),
    )

    service = get_hit_list_service()
    requirements = service.get_fit_requirements()
    if requirements.empty:
        st.warning(translate_text(lang, "hit_list.no_fits"))
        st.sidebar.markdown("---")
        display_sync_status(language_code=lang)
        render_legal_notice()
        return

    fit_doctrines = service.get_fit_doctrines(requirements["fit_id"].unique().tolist())

    # -----------------------------------------------------------------------
    # Filters
    # -----------------------------------------------------------------------
    with st.container(border=True):
        fit_ids, search_text, col_items = _render_scope_filters(requirements, fit_doctrines, lang)

        # A wrapping row: each control keeps its own width and moves to the next
        # line when the row is full. "Show" and "Source" depend on the hit
        # list, so they are rendered later into the slots reserved here.
        controls = st.container(horizontal=True)
        coverage_days = controls.segmented_control(
            translate_text(lang, "hit_list.filter_coverage_days"),
            options=list(COVERAGE_DAY_OPTIONS),
            default=DEFAULT_COVERAGE_DAYS,
            required=True,
            help=translate_text(lang, "hit_list.filter_coverage_days_help"),
            key="hit_list_coverage_days",
        )
        days = f"{coverage_days:g}"
        scoped = requirements if fit_ids is None else (
            requirements[requirements["fit_id"].isin(fit_ids)]
        )
        slot_show = controls.container(width="content")
        slot_source = controls.container(width="content")
        categories = controls.pills(
            translate_text(lang, "hit_list.filter_categories"),
            options=sorted(scoped["category_name"].dropna().unique()),
            selection_mode="multi",
            key="hit_list_categories",
        )
        urgency_labels = {
            "all": translate_text(lang, "hit_list.source_all"),
            "critical": translate_text(lang, "hit_list.critical"),
            "understocked": translate_text(lang, "hit_list.needs_attention"),
            "healthy": translate_text(lang, "pricer.stock.healthy"),
        }
        st.session_state.setdefault("hit_list_urgency", "all")
        urgency = controls.segmented_control(
            translate_text(lang, "hit_list.filter_urgency"),
            options=list(urgency_labels),
            required=True,
            format_func=lambda key: (
                f"{STOCK_BANDS.icons.get(key, '')} {urgency_labels[key]}".strip()
            ),
            help=stock_bands_help(STOCK_BANDS),
            key="hit_list_urgency",
        )

    try:
        hit_list = service.get_hit_list(
            requirements, coverage_days, fit_ids=fit_ids, language_code=lang
        )
    except HitListUnavailable as exc:
        logger.error("Hit list data load failed: %s", exc)
        st.error(translate_text(lang, "hit_list.error_loading_data"))
        st.stop()

    item_labels = hit_list.items.set_index("type_id")["type_name"].sort_values(
        key=lambda names: names.str.lower()
    )
    item_ids = col_items.multiselect(
        translate_text(lang, "hit_list.filter_items"),
        options=item_labels.index.tolist(),
        format_func=item_labels.get,
        placeholder=translate_text(lang, "hit_list.filter_items_all"),
        wrap=True,
        select_all=False,
        key="hit_list_item_ids",
    )

    sales_known = hit_list.sales_known
    if not sales_known:
        st.warning(translate_text(lang, "hit_list.sales_unavailable"))

    # The "Show" filter is offered only for needs that are known.
    show_options = [key for key in (*SHOW_COLUMNS, "all") if sales_known or key != "coverage"]
    if st.session_state.get("hit_list_show") not in show_options:
        st.session_state["hit_list_show"] = "needs"
    show = slot_show.segmented_control(
        translate_text(lang, "hit_list.filter_show"),
        options=show_options,
        required=True,
        format_func=lambda key: translate_text(lang, f"hit_list.show_{key}", days=days),
        key="hit_list_show",
    )

    # Offered only when the SDE flags were read: an unknown flag is not "not buildable".
    source = "all"
    if hit_list.buildable_known:
        st.session_state.setdefault("hit_list_source", "all")
        source = slot_source.segmented_control(
            translate_text(lang, "hit_list.filter_source"),
            options=["all", *SOURCE_FLAGS],
            required=True,
            format_func=lambda key: translate_text(lang, f"hit_list.source_{key}"),
            help=translate_text(lang, "hit_list.filter_source_help"),
            key="hit_list_source",
        )
    else:
        st.warning(translate_text(lang, "hit_list.buildable_unavailable"))

    # -----------------------------------------------------------------------
    # Metrics, table, shopping list
    # -----------------------------------------------------------------------
    items = filter_items(hit_list.items, categories, search_text, source, item_ids, urgency)
    _render_metrics(items, sales_known, days, lang)

    view = apply_show_filter(items, show).reset_index(drop=True)
    with st.container(horizontal=True, vertical_alignment="bottom"):
        basis = _render_basis(days, lang) if sales_known else "target"
        caption = st.empty()
    summary = translate_text(
        lang, "hit_list.table_caption", shown=len(view), total=len(items),
        show=translate_text(lang, f"hit_list.show_{show}", days=days),
    )
    if view.empty:
        with st.container(horizontal=True, vertical_alignment="center"):
            st.info(translate_text(lang, "hit_list.empty_view"))
            st.button(translate_text(lang, "hit_list.clear_filters"), on_click=_clear_item_filters)
    else:
        view = with_buy_quantities(view, basis)
        selected_rows = _render_items_table(view, hit_list.fits, coverage_days, sales_known, lang)
        selected = view.iloc[selected_rows]
        if selected_rows:
            summary += translate_text(lang, "hit_list.selected_count", count=len(selected_rows))
        _render_shopping_list(
            selected if selected_rows else view, len(selected_rows), sales_known, lang
        )
        _render_fit_breakdown(selected, hit_list.fits, fit_doctrines, lang)
    caption.caption(summary)

    st.sidebar.markdown("---")
    display_sync_status(language_code=lang)

    render_legal_notice()


if __name__ == "__main__":
    main()
