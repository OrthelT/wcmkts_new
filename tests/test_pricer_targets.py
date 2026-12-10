"""Tests for doctrine target quantities on the Pricer page.

Covers the target quantity attached to each priced item, stock as a percent
of that target, and the "below target" row filter.
"""

from unittest.mock import Mock

import pandas as pd
import pytest
from sqlalchemy import create_engine, text

from domain.pricer import (
    InputFormat,
    LocalPriceData,
    ParsedItem,
    PricedItem,
    PricerResult,
    SlotType,
)
from services.pricer_service import PricerService, compute_fit_availability


def _make_item(
    *,
    type_id: int = 1,
    quantity: int = 1,
    local_sell_volume: int = 0,
    target_qty: int | None = None,
    has_local_data: bool = True,
) -> PricedItem:
    parsed = ParsedItem(
        type_name="Module",
        quantity=quantity,
        type_id=type_id,
        resolved_name="Module",
        category_name="Module",
        slot_type=SlotType.LOW,
    )
    return PricedItem(
        image_url=f"https://images.evetech.net/types/{type_id}/icon",
        item=parsed,
        local_sell_volume=local_sell_volume,
        target_qty=target_qty,
        has_local_data=has_local_data,
    )


# =============================================================================
# PricedItem: stock as a percent of target
# =============================================================================


@pytest.mark.parametrize(
    "stock, target_qty, want",
    [
        (50, 200, 25.0),
        (200, 200, 100.0),
        (500, 200, 250.0),
        (0, 200, 0.0),
    ],
)
def test_pct_of_target_is_local_sell_volume_over_target(stock, target_qty, want):
    item = _make_item(local_sell_volume=stock, target_qty=target_qty)

    assert item.pct_of_target == want


def test_pct_of_target_is_none_for_item_without_target():
    item = _make_item(local_sell_volume=50, target_qty=None)

    assert item.pct_of_target is None


def test_pct_of_target_is_none_for_zero_target():
    item = _make_item(local_sell_volume=50, target_qty=0)

    assert item.pct_of_target is None


def test_pct_of_target_is_none_when_local_stock_is_unknown():
    # A failed local lookup leaves local_sell_volume at 0. Reporting 0% of
    # target would claim the market is empty when the stock is unknown.
    item = _make_item(local_sell_volume=0, target_qty=200, has_local_data=False)

    assert item.pct_of_target is None


def test_dataframe_has_target_columns_as_numbers():
    result = PricerResult(
        items=[
            _make_item(type_id=1, local_sell_volume=50, target_qty=200),
            _make_item(type_id=2, local_sell_volume=50, target_qty=None),
        ],
        input_type=InputFormat.MULTIBUY,
    )

    df = result.to_dataframe()

    assert df["Target"].iloc[0] == 200
    assert pd.isna(df["Target"].iloc[1])
    assert df["% of Target"].iloc[0] == 25.0
    assert pd.isna(df["% of Target"].iloc[1])


def test_dataframe_target_columns_are_numeric_when_no_item_has_a_target():
    # All-None columns default to object dtype, which breaks numeric
    # comparison and the progress column.
    result = PricerResult(
        items=[_make_item(type_id=1, local_sell_volume=50, target_qty=None)],
        input_type=InputFormat.MULTIBUY,
    )

    df = result.to_dataframe()

    assert df["Target"].dtype == "float64"
    assert df["% of Target"].dtype == "float64"


# =============================================================================
# Fit availability: target compared with the stock the row displays
# =============================================================================


def _eft_result(items: list[PricedItem]) -> PricerResult:
    return PricerResult(
        items=items, input_type=InputFormat.EFT, fit_name="Fit", ship_name="Rifter"
    )


def test_fit_availability_carries_target_qty():
    result = _eft_result([_make_item(type_id=1, local_sell_volume=10, target_qty=40)])

    summary = compute_fit_availability(result)

    assert summary.items[0].target_qty == 40
    assert summary.items[0].pct_of_target == 25.0


def test_fit_availability_pct_uses_equivalent_stock_when_supplied():
    result = _eft_result([_make_item(type_id=1, local_sell_volume=10, target_qty=40)])

    summary = compute_fit_availability(result, aggregated_stock={1: 30})

    assert summary.items[0].stock_used == 30
    assert summary.items[0].pct_of_target == 75.0


def test_fit_availability_pct_is_none_when_stock_is_unknown():
    result = _eft_result(
        [_make_item(type_id=1, target_qty=40, has_local_data=False)]
    )

    summary = compute_fit_availability(result)

    assert summary.items[0].target_qty == 40
    assert summary.items[0].pct_of_target is None


# =============================================================================
# PricerService: target quantities come from the doctrine repository
# =============================================================================


def _build_service(doctrine_repo) -> PricerService:
    sde_engine = create_engine("sqlite:///:memory:")
    with sde_engine.begin() as conn:
        conn.execute(text(
            "CREATE TABLE sdetypes ("
            " typeID INTEGER PRIMARY KEY, typeName TEXT, groupName TEXT,"
            " categoryName TEXT, volume REAL, repackagedVolume REAL)"
        ))
        conn.execute(text(
            "CREATE TABLE localizations (type_id INTEGER, language TEXT, type_name TEXT)"
        ))
        conn.execute(text(
            "INSERT INTO sdetypes VALUES "
            " (34, 'Tritanium', 'Mineral', 'Material', 0.01, NULL),"
            " (35, 'Pyerite', 'Mineral', 'Material', 0.01, NULL)"
        ))
    sde_db = Mock()
    sde_db.engine = sde_engine

    mkt_engine = create_engine("sqlite:///:memory:")
    with mkt_engine.begin() as conn:
        conn.execute(text(
            "CREATE TABLE marketstats (type_id INTEGER, avg_volume REAL,"
            " days_remaining REAL, total_volume_remain INTEGER)"
        ))
        conn.execute(text(
            "CREATE TABLE doctrines (type_id INTEGER, ship_name TEXT, fits_on_mkt INTEGER)"
        ))
    mkt_db = Mock()
    mkt_db.engine = mkt_engine

    market_repo = Mock()
    market_repo.get_local_prices.return_value = {
        34: LocalPriceData(type_id=34, min_sell_price=5.0, total_sell_volume=300),
        35: LocalPriceData(type_id=35, min_sell_price=9.0, total_sell_volume=700),
    }
    price_service = Mock()
    price_service.get_jita_prices.return_value = {}

    return PricerService(
        sde_db, mkt_db, market_repo, price_service, doctrine_repo=doctrine_repo
    )


def test_price_input_attaches_target_qty_to_doctrine_items_only():
    doctrine_repo = Mock()
    doctrine_repo.get_target_quantities_or_none.return_value = pd.DataFrame(
        [{"type_id": 34, "target_qty": 1200}]
    )
    service = _build_service(doctrine_repo)

    result = service.price_input("Tritanium\t10\nPyerite\t10")

    by_id = {item.type_id: item for item in result.items}
    assert by_id[34].target_qty == 1200
    assert by_id[34].pct_of_target == 25.0
    assert by_id[35].target_qty is None


def test_price_input_without_doctrine_repo_leaves_targets_empty():
    service = _build_service(doctrine_repo=None)

    result = service.price_input("Tritanium\t10")

    assert result.items[0].target_qty is None
    assert result.targets_unavailable is True


def test_price_input_flags_targets_unavailable_when_lookup_fails():
    # A failed lookup must not look like "no item has a target".
    doctrine_repo = Mock()
    doctrine_repo.get_target_quantities_or_none.return_value = None
    service = _build_service(doctrine_repo)

    result = service.price_input("Tritanium\t10")

    assert result.targets_unavailable is True
    assert result.items[0].target_qty is None


def test_price_input_targets_available_when_lookup_succeeds():
    doctrine_repo = Mock()
    doctrine_repo.get_target_quantities_or_none.return_value = pd.DataFrame(
        columns=["type_id", "target_qty"]
    )
    service = _build_service(doctrine_repo)

    result = service.price_input("Tritanium\t10")

    assert result.targets_unavailable is False


def test_price_input_marks_stock_unknown_when_local_read_fails():
    # get_local_prices() returns no entries when its query fails. The item then
    # has unknown stock, not zero stock, so it must not show 0% of target.
    doctrine_repo = Mock()
    doctrine_repo.get_target_quantities_or_none.return_value = pd.DataFrame(
        [{"type_id": 34, "target_qty": 1200}]
    )
    service = _build_service(doctrine_repo)
    service._market_repo.get_local_prices.return_value = {}

    result = service.price_input("Tritanium\t10")

    item = result.items[0]
    assert item.target_qty == 1200
    assert item.has_local_data is False
    assert item.pct_of_target is None


def test_get_local_prices_returns_no_entries_when_the_query_fails():
    from repositories.market_orders_repo import MarketOrdersRepository

    db = Mock()
    db.engine.connect.side_effect = Exception("database disk image is malformed")
    repo = MarketOrdersRepository(db)

    assert repo.get_local_prices([34, 35]) == {}


def test_get_local_prices_returns_zero_volume_entry_for_item_without_orders():
    from repositories.market_orders_repo import MarketOrdersRepository

    engine = create_engine("sqlite:///:memory:")
    with engine.begin() as conn:
        conn.execute(text(
            "CREATE TABLE marketorders (type_id INTEGER, is_buy_order INTEGER,"
            " price REAL, volume_remain INTEGER)"
        ))
        conn.execute(text("INSERT INTO marketorders VALUES (34, 0, 5.0, 300)"))
    db = Mock()
    db.engine = engine
    repo = MarketOrdersRepository(db)

    prices = repo.get_local_prices([34, 35])

    assert prices[34].total_sell_volume == 300
    assert prices[35].total_sell_volume == 0


def test_price_input_skips_null_target_quantity():
    # ship_targets.ship_target can be NULL, which makes MAX(fit_qty * NULL) NULL.
    doctrine_repo = Mock()
    doctrine_repo.get_target_quantities_or_none.return_value = pd.DataFrame(
        [{"type_id": 34, "target_qty": None}]
    )
    service = _build_service(doctrine_repo)

    result = service.price_input("Tritanium\t10")

    assert result.items[0].target_qty is None


# =============================================================================
# Row filter: below target
# =============================================================================


def _table(pcts: list) -> pd.DataFrame:
    return pd.DataFrame(
        {"type_id": list(range(1, len(pcts) + 1)), "% of Target": pcts}
    )


def test_below_target_filter_keeps_only_rows_under_100_percent():
    from pages.pricer import BELOW_TARGET_FILTER, apply_row_filters

    df = _table([25.0, 99.9, 100.0, 250.0, None])

    filtered = apply_row_filters(df, [BELOW_TARGET_FILTER])

    assert filtered["type_id"].tolist() == [1, 2]


def test_no_selected_filter_keeps_every_row():
    from pages.pricer import apply_row_filters

    df = _table([25.0, 100.0, None])

    filtered = apply_row_filters(df, [])

    assert filtered["type_id"].tolist() == [1, 2, 3]


def test_below_target_filter_returns_no_rows_when_no_item_has_a_target():
    from pages.pricer import BELOW_TARGET_FILTER, apply_row_filters

    df = pd.DataFrame({"type_id": [1, 2], "% of Target": [None, None]})

    filtered = apply_row_filters(df, [BELOW_TARGET_FILTER])

    assert filtered.empty


# =============================================================================
# Row filter: above Jita price
# =============================================================================


def _price_table(rows: list[tuple[float, float]]) -> pd.DataFrame:
    """Rows of (local sell, Jita sell); type_id is the 1-based row number."""
    return pd.DataFrame(
        {
            "type_id": list(range(1, len(rows) + 1)),
            "Local Sell": [local for local, _ in rows],
            "Jita Sell": [jita for _, jita in rows],
        }
    )


def test_above_jita_filter_keeps_rows_with_local_sell_over_the_jita_percent():
    from pages.pricer import ABOVE_JITA_FILTER, apply_row_filters

    # Jita sell 100 with a 120% threshold: only a local sell above 120 passes.
    df = _price_table([(121.0, 100.0), (120.0, 100.0), (110.0, 100.0), (80.0, 100.0)])

    filtered = apply_row_filters(df, [ABOVE_JITA_FILTER], above_jita_pct=120)

    assert filtered["type_id"].tolist() == [1]


def test_above_jita_filter_uses_the_given_percent():
    from pages.pricer import ABOVE_JITA_FILTER, apply_row_filters

    df = _price_table([(121.0, 100.0), (151.0, 100.0)])

    filtered = apply_row_filters(df, [ABOVE_JITA_FILTER], above_jita_pct=150)

    assert filtered["type_id"].tolist() == [2]


def test_above_jita_filter_drops_rows_without_a_jita_price():
    # A failed Jita lookup stores 0. Any local price beats 0, so without this
    # exclusion the filter would claim the item sells above Jita.
    from pages.pricer import ABOVE_JITA_FILTER, apply_row_filters

    df = _price_table([(500.0, 0.0), (500.0, 100.0)])

    filtered = apply_row_filters(df, [ABOVE_JITA_FILTER], above_jita_pct=120)

    assert filtered["type_id"].tolist() == [2]


def test_above_jita_filter_drops_rows_without_local_sell_orders():
    from pages.pricer import ABOVE_JITA_FILTER, apply_row_filters

    df = _price_table([(0.0, 100.0)])

    filtered = apply_row_filters(df, [ABOVE_JITA_FILTER], above_jita_pct=120)

    assert filtered.empty


def test_two_selected_filters_keep_rows_that_pass_both():
    from pages.pricer import ABOVE_JITA_FILTER, BELOW_TARGET_FILTER, apply_row_filters

    df = _price_table([(130.0, 100.0), (130.0, 100.0), (80.0, 100.0)])
    df["% of Target"] = [25.0, 150.0, 25.0]

    filtered = apply_row_filters(
        df, [BELOW_TARGET_FILTER, ABOVE_JITA_FILTER], above_jita_pct=120
    )

    assert filtered["type_id"].tolist() == [1]


def test_above_jita_pill_label_names_the_percent():
    from ui.i18n import translate_text

    assert "120%" in translate_text("en", "pricer.filter.above_jita", pct=120)


# =============================================================================
# Which filter pills are offered
# =============================================================================


def test_filters_offered_follow_the_columns_shown():
    from pages.pricer import (
        ABOVE_JITA_FILTER,
        BELOW_TARGET_FILTER,
        available_row_filters,
    )

    assert available_row_filters(show_targets=True, show_jita=True) == [
        BELOW_TARGET_FILTER,
        ABOVE_JITA_FILTER,
    ]
    assert available_row_filters(show_targets=False, show_jita=True) == [ABOVE_JITA_FILTER]
    assert available_row_filters(show_targets=True, show_jita=False) == [BELOW_TARGET_FILTER]
    assert available_row_filters(show_targets=False, show_jita=False) == []


def test_targets_are_not_shown_when_the_lookup_failed(monkeypatch):
    import pages.pricer as pricer

    monkeypatch.setattr(pricer, "ss_get", lambda key, default=None: True)
    unavailable = PricerResult(items=[_make_item()], targets_unavailable=True)
    available = PricerResult(items=[_make_item()], targets_unavailable=False)

    assert pricer.targets_shown(unavailable) is False
    assert pricer.targets_shown(available) is True


# =============================================================================
# i18n
# =============================================================================

TARGET_KEYS = [
    "pricer.show_targets",
    "pricer.show_targets_help",
    "pricer.column_target",
    "pricer.column_target_help",
    "pricer.column_pct_of_target",
    "pricer.column_pct_of_target_help",
    "pricer.filter.label",
    "pricer.filter.below_target",
    "pricer.filter.above_jita",
    "pricer.filter.no_matches",
    "pricer.targets_unavailable",
]


def test_target_keys_present_in_all_languages():
    from ui.i18n import TRANSLATIONS

    for lang, table in TRANSLATIONS.items():
        for key in TARGET_KEYS:
            assert key in table, f"missing {key} in {lang}"


def _bands(critical=20, lower=80):
    from ui.stock_target import StockBands

    names = ["critical", "understocked", "healthy"]
    return StockBands(critical, lower,
                      colors={n: f"color-{n}" for n in names},
                      icons={n: f"icon-{n}" for n in names})


DEFAULT_BANDS = _bands()


@pytest.mark.parametrize("percentage,band", [
    (0, "critical"), (19.99, "critical"), (20, "understocked"),
    (51, "understocked"), (79.99, "understocked"), (80, "healthy"),
    (100, "healthy"), (120.01, "healthy"), (150, "healthy"),
    (None, None), (float("nan"), None),
    # Values that display as a band edge at two decimals take that edge's band.
    (19.997, "understocked"), (79.996, "healthy"),
])
def test_stock_target_bands(percentage, band):
    from ui.stock_target import stock_target_band, stock_target_label, stock_target_style

    assert stock_target_band(percentage, DEFAULT_BANDS) == band
    if band is None:
        assert stock_target_label(percentage, "en", DEFAULT_BANDS) == ""
        assert stock_target_style(percentage, DEFAULT_BANDS) == ""
    else:
        assert stock_target_label(percentage, "en", DEFAULT_BANDS)
        assert f"color-{band}" in stock_target_style(percentage, DEFAULT_BANDS)


@pytest.mark.parametrize("highlight_doctrine", [True, False])
def test_pricer_target_cells_are_colored_and_keep_pct_above_100(monkeypatch, highlight_doctrine):
    from types import SimpleNamespace
    import pages.pricer as pricer

    monkeypatch.setattr(pricer, "ss_get", lambda key, default=None:
                        highlight_doctrine if key == "pricer_highlight_doctrine" else default)
    monkeypatch.setattr(pricer, "apply_localized_names", lambda df, *a, **k: df)
    monkeypatch.setattr(pricer, "_render_row_filters", lambda *a, **k: [])
    editor = Mock()
    monkeypatch.setattr(pricer.st, "data_editor", editor)
    result = PricerResult(items=[
        _make_item(type_id=1, local_sell_volume=150, target_qty=100),
        _make_item(type_id=2, local_sell_volume=50, target_qty=100),
        _make_item(type_id=3, has_local_data=False, target_qty=100),
    ])
    pricer._render_items_table(result, SimpleNamespace(short_name="4H"), None, "en")
    styled = editor.call_args.args[0]
    assert styled.data["% of Target"].iloc[0] == 150
    assert styled.data["Stock Status"].tolist() == ["Healthy", "Understocked", ""]
    # Exercise pandas' actual styling pipeline, including row highlighting.
    styled._compute()
    column = styled.data.columns.get_loc("% of Target")
    colors = pricer.STOCK_BANDS.colors
    assert ("background-color", colors["healthy"]) in styled.ctx[(0, column)]
    assert ("background-color", colors["understocked"]) in styled.ctx[(1, column)]
    assert "Stock Status" in editor.call_args.kwargs["disabled"]
    config = editor.call_args.kwargs["column_config"]["% of Target"]
    assert config["type_config"]["type"] == "number"
    assert config["type_config"]["format"] == "%.2f%%"
    assert "max_value" not in config["type_config"] or config["type_config"]["max_value"] is None


def test_stock_band_settings_drive_labels_and_help(monkeypatch):
    from ui.stock_target import stock_target_band
    import pages.pricer as pricer

    assert stock_target_band(75, _bands(10, 70)) == "healthy"
    assert stock_target_band(65, _bands(10, 70)) == "understocked"
    monkeypatch.setattr(pricer, "STOCK_BANDS", _bands(10, 70))
    help_text = pricer._target_column_config("en")["Stock Status"]["help"]
    assert help_text == "<10%: icon-critical | 10–<70%: icon-understocked | ≥70%: icon-healthy"


def _settings_service_with(settings: dict):
    from settings_service import SettingsService

    # SettingsService caches one process-wide dict; bypass it to test a given file.
    service = SettingsService.__new__(SettingsService)
    service.settings = settings
    return service


def test_committed_settings_have_valid_stock_bands():
    """The Pricer page reads the bands at import and does not catch a bad order."""
    import tomllib
    from pathlib import Path

    settings_path = Path(__file__).resolve().parent.parent / "settings.toml"
    with open(settings_path, "rb") as f:
        settings = tomllib.load(f)
    service = _settings_service_with(settings)
    critical, lower = service.pricer_stock_bands
    assert 0 <= critical < lower
    # Colours and icons are looked up by band name; a missing or extra key is a config error.
    bands = {"critical", "understocked", "healthy"}
    assert set(service.pricer_stock_colors) == bands
    assert set(service.pricer_stock_icons) == bands


def test_misordered_stock_bands_are_rejected():
    settings = {"pricer": {"stock_critical_pct": 80, "stock_healthy_min_pct": 20}}
    with pytest.raises(ValueError):
        _settings_service_with(settings).pricer_stock_bands


def test_stock_status_labels_available_in_all_languages():
    from ui.i18n import TRANSLATIONS, translate_text

    keys = [f"pricer.stock.{key}" for key in
            ["status", "critical", "understocked", "healthy"]]
    for language, translations in TRANSLATIONS.items():
        for key in keys:
            assert key in translations
            assert translate_text(language, key) != key
