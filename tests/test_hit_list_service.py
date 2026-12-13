"""Tests for the Hit List service, its settings, and the page's pure helpers."""

from unittest.mock import MagicMock, patch

import pandas as pd
import pytest

from services.hit_list_service import (
    FIT_BREAKDOWN_COLUMNS,
    FIT_REQUIREMENT_COLUMNS,
    HIT_LIST_COLUMNS,
    HitListService,
    HitListUnavailable,
    build_fit_breakdown,
    build_fit_requirements,
    build_fit_supply,
    with_buy_quantities,
    build_hit_list,
)

HURRICANE, DRAKE = 24702, 24698
DCU, PASTE, EXTENDER = 2048, 28668, 3841


def _fit_row(fit_id, ship_id, ship_name, type_id, type_name, fit_qty, category="Module"):
    return {
        "fit_id": fit_id,
        "ship_id": ship_id,
        "ship_name": ship_name,
        "type_id": type_id,
        "type_name": type_name,
        "fit_qty": fit_qty,
        "category_name": category,
        "group_name": "Group",
    }


def _fits_df() -> pd.DataFrame:
    """Two fits. Both use Damage Control II; only the Hurricane uses paste."""
    return pd.DataFrame(
        [
            _fit_row(1, HURRICANE, "Hurricane", HURRICANE, "Hurricane", 1, "Ship"),
            _fit_row(1, HURRICANE, "Hurricane", DCU, "Damage Control II", 1),
            _fit_row(1, HURRICANE, "Hurricane", PASTE, "Nanite Repair Paste", 50, "Charge"),
            _fit_row(2, DRAKE, "Drake", DRAKE, "Drake", 1, "Ship"),
            _fit_row(2, DRAKE, "Drake", DCU, "Damage Control II", 1),
            _fit_row(2, DRAKE, "Drake", EXTENDER, "Large Shield Extender II", 3),
        ]
    )


def _targets_df() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {"fit_id": 1, "fit_name": "Hurricane DPS", "ship_target": 100},
            {"fit_id": 2, "fit_name": "Drake Links", "ship_target": 10},
        ]
    )


def _requirements() -> pd.DataFrame:
    return build_fit_requirements(_fits_df(), _targets_df())


def _by_type(items: pd.DataFrame) -> pd.DataFrame:
    return items.set_index("type_id")


# =============================================================================
# build_fit_requirements
# =============================================================================

class TestBuildFitRequirements:
    def test_required_qty_is_fit_qty_times_ship_target(self):
        req = _requirements()

        assert list(req.columns) == FIT_REQUIREMENT_COLUMNS
        paste = req[req["type_id"] == PASTE].iloc[0]
        assert paste["required_qty"] == 50 * 100
        assert paste["fit_name"] == "Hurricane DPS"

    def test_fit_without_a_ship_target_contributes_no_rows(self):
        targets = _targets_df()[lambda df: df["fit_id"] == 1]

        req = build_fit_requirements(_fits_df(), targets)

        assert set(req["fit_id"]) == {1}

    @pytest.mark.parametrize(
        "fits, targets",
        [
            (pd.DataFrame(), _targets_df()),
            (_fits_df(), pd.DataFrame()),
            (_fits_df().drop(columns=["fit_qty"]), _targets_df()),
        ],
    )
    def test_missing_input_returns_empty_frame_with_columns(self, fits, targets):
        req = build_fit_requirements(fits, targets)

        assert req.empty
        assert list(req.columns) == FIT_REQUIREMENT_COLUMNS


# =============================================================================
# build_hit_list
# =============================================================================

class TestBuildHitList:
    def test_target_is_largest_requirement_across_fits(self):
        items = _by_type(build_hit_list(_requirements(), {DCU: 40}, {}, 14))

        # Hurricane needs 1 x 100, Drake needs 1 x 10: fits share the stock.
        assert items.loc[DCU, "target_qty"] == 100
        assert items.loc[DCU, "need_target"] == 60
        assert items.loc[DCU, "target_pct"] == pytest.approx(40.0)
        assert items.loc[DCU, "fit_count"] == 2

    def test_stock_above_target_needs_nothing(self):
        items = _by_type(build_hit_list(_requirements(), {DCU: 250}, {}, 14))

        assert items.loc[DCU, "need_target"] == 0
        assert items.loc[DCU, "target_pct"] == pytest.approx(250.0)

    def test_item_without_sell_orders_has_zero_stock(self):
        items = _by_type(build_hit_list(_requirements(), {}, {}, 14))

        assert items.loc[PASTE, "stock"] == 0
        assert items.loc[PASTE, "need_target"] == 5000

    def test_coverage_need_rounds_up_to_whole_units(self):
        # 2.5 a day for 14 days is 35; 0.1 a day is 1.4, which needs 2 units.
        avg_daily = {DCU: 2.5, EXTENDER: 0.1}

        items = _by_type(build_hit_list(_requirements(), {DCU: 10}, avg_daily, 14))

        assert items.loc[DCU, "need_coverage"] == 25
        assert items.loc[DCU, "days_remaining"] == pytest.approx(4.0)
        assert items.loc[EXTENDER, "need_coverage"] == 2

    def test_coverage_need_ignores_floating_point_noise(self):
        # 15 / 30 * 14 evaluates to 7.000000000000001; the need is 7, not 8.
        items = _by_type(build_hit_list(_requirements(), {}, {DCU: 15 / 30}, 14))

        assert items.loc[DCU, "need_coverage"] == 7

    def test_item_with_no_sales_has_no_coverage_need_and_blank_days(self):
        items = _by_type(build_hit_list(_requirements(), {DCU: 5}, {PASTE: 1.0}, 14))

        assert items.loc[DCU, "need_coverage"] == 0
        assert pd.isna(items.loc[DCU, "days_remaining"])

    def test_need_max_is_the_larger_need(self):
        avg_daily = {DCU: 20.0, PASTE: 1.0}

        items = _by_type(build_hit_list(_requirements(), {DCU: 90, PASTE: 0}, avg_daily, 14))

        # DCU: 10 to target, 190 for 14 days. Paste: 5000 to target, 14 for 14 days.
        assert items.loc[DCU, "need_max"] == 190
        assert items.loc[PASTE, "need_max"] == 5000

    def test_unknown_sales_leave_coverage_empty_not_zero(self):
        items = _by_type(build_hit_list(_requirements(), {DCU: 40}, None, 14))

        assert items["need_coverage"].isna().all()
        assert items["days_remaining"].isna().all()
        assert items.loc[DCU, "need_max"] == 60

    def test_ships_list_largest_requirement_first_without_duplicates(self):
        fits = pd.concat(
            [
                _fits_df(),
                # A second Hurricane fit: the ship name must not repeat.
                pd.DataFrame([_fit_row(3, HURRICANE, "Hurricane", DCU, "Damage Control II", 1)]),
            ]
        )
        targets = pd.concat(
            [_targets_df(), pd.DataFrame([{"fit_id": 3, "fit_name": "Cane 2", "ship_target": 5}])]
        )

        items = _by_type(build_hit_list(build_fit_requirements(fits, targets), {}, {}, 14))

        assert items.loc[DCU, "ships"] == ["Hurricane", "Drake"]
        assert items.loc[DCU, "fit_count"] == 3

    def test_rows_sorted_lowest_percent_of_target_first(self):
        stock = {HURRICANE: 90, DRAKE: 1, DCU: 50, PASTE: 5000, EXTENDER: 0}

        items = build_hit_list(_requirements(), stock, {}, 14)

        assert list(items["type_id"]) == [EXTENDER, DRAKE, DCU, HURRICANE, PASTE]
        assert list(items.columns) == HIT_LIST_COLUMNS

    def test_buildable_flag_comes_from_the_given_flags(self):
        flags = {HURRICANE: True, DCU: True, PASTE: False}

        items = _by_type(build_hit_list(_requirements(), {}, {}, 14, flags))

        assert bool(items.loc[HURRICANE, "is_buildable"]) is True
        assert bool(items.loc[PASTE, "is_buildable"]) is False
        # A type the SDE has no flag for is unknown, not "not buildable".
        assert pd.isna(items.loc[EXTENDER, "is_buildable"])

    def test_unknown_buildable_flags_leave_the_column_empty(self):
        items = build_hit_list(_requirements(), {}, {}, 14, None)

        assert items["is_buildable"].isna().all()

    def test_empty_requirements_return_empty_frame_with_columns(self):
        items = build_hit_list(_requirements().iloc[0:0], {}, {}, 14)

        assert items.empty
        assert list(items.columns) == HIT_LIST_COLUMNS


# =============================================================================
# build_fit_breakdown
# =============================================================================

class TestBuildFitBreakdown:
    def _doctrines(self) -> pd.DataFrame:
        return pd.DataFrame(
            [
                {"fit_id": 1, "doctrine_id": 10, "doctrine_label": "Hurricane"},
                {"fit_id": 1, "doctrine_id": 11, "doctrine_label": "Ferox"},
                {"fit_id": 2, "doctrine_id": 10, "doctrine_label": "Hurricane"},
            ]
        )

    def test_lists_every_fit_of_the_selected_items(self):
        req = _requirements()
        items = build_hit_list(req, {DCU: 40, PASTE: 1200}, {}, 14)
        selected = items[items["type_id"].isin([DCU, PASTE])]

        fits = build_fit_supply(req, items)
        breakdown = build_fit_breakdown(fits, selected, self._doctrines())

        assert list(breakdown.columns) == FIT_BREAKDOWN_COLUMNS
        assert len(breakdown) == 3
        assert set(breakdown["type_id"]) == {DCU, PASTE}

    def test_fits_supplied_and_capped_cover_percent(self):
        req = _requirements()
        items = build_hit_list(req, {DCU: 40, PASTE: 1200}, {}, 14)

        fits = build_fit_supply(req, items)
        breakdown = build_fit_breakdown(fits, items, self._doctrines())
        rows = breakdown.set_index(["type_id", "fit_id"])

        # 1200 paste at 50 per fit supplies 24 of the 100 Hurricanes.
        assert rows.loc[(PASTE, 1), "fits_supplied"] == 24
        assert rows.loc[(PASTE, 1), "cover_pct"] == pytest.approx(24.0)
        # 40 Damage Controls supply 40 Drakes against a target of 10: capped.
        assert rows.loc[(DCU, 2), "fits_supplied"] == 40
        assert rows.loc[(DCU, 2), "cover_pct"] == pytest.approx(100.0)

    def test_doctrine_labels_joined_and_missing_doctrine_is_blank(self):
        req = _requirements()
        items = build_hit_list(req, {}, {}, 14)

        fits = build_fit_supply(req, items)
        breakdown = build_fit_breakdown(fits, items, self._doctrines().iloc[:2])
        rows = breakdown.set_index(["type_id", "fit_id"])

        assert rows.loc[(DCU, 1), "doctrines"] == "Ferox, Hurricane"
        assert rows.loc[(DCU, 2), "doctrines"] == ""

    def test_uses_the_item_name_shown_in_the_table(self):
        req = _requirements()
        items = build_hit_list(req, {}, {}, 14)
        items.loc[items["type_id"] == DCU, "type_name"] = "损伤控制 II"

        fits = build_fit_supply(req, items)
        breakdown = build_fit_breakdown(fits, items[items["type_id"] == DCU], self._doctrines())

        assert set(breakdown["type_name"]) == {"损伤控制 II"}

    def test_no_selected_items_returns_empty_frame(self):
        req = _requirements()
        items = build_hit_list(req, {}, {}, 14)

        fits = build_fit_supply(req, items)
        breakdown = build_fit_breakdown(fits, items.iloc[0:0], self._doctrines())

        assert breakdown.empty
        assert list(breakdown.columns) == FIT_BREAKDOWN_COLUMNS


# =============================================================================
# HitListService
# =============================================================================

def _stats_df(stock: dict[int, int]) -> pd.DataFrame:
    return pd.DataFrame(
        [{"type_id": tid, "total_volume_remain": units} for tid, units in stock.items()]
    )


def _volume_df(avg_daily: dict[int, float]) -> pd.DataFrame:
    return pd.DataFrame(
        [
            {"type_id": tid, "volume_30d": avg * 30, "avg_volume_30d": avg}
            for tid, avg in avg_daily.items()
        ],
        columns=["type_id", "volume_30d", "avg_volume_30d"],
    )


def _make_service(stock=None, avg_daily=None, equivalents_service=None, sde_repo=None):
    doctrine_repo = MagicMock()
    doctrine_repo.get_all_fits.return_value = _fits_df()
    doctrine_repo.get_all_targets.return_value = _targets_df()
    market_repo = MagicMock()
    market_repo.get_all_stats.return_value = _stats_df(
        {DCU: 40, PASTE: 1200} if stock is None else stock
    )
    market_repo.get_30day_volume_metrics.return_value = _volume_df(
        {DCU: 2.0} if avg_daily is None else avg_daily
    )
    service = HitListService(
        doctrine_repo, market_repo, sde_repo=sde_repo, equivalents_service=equivalents_service
    )
    return service, doctrine_repo, market_repo


class TestHitListService:
    def test_complete_fits_include_the_hidden_bottleneck(self):
        from pages.hit_list import _ship_labels, apply_show_filter, filter_items

        sde = MagicMock()
        sde.get_buildable_flags.return_value = {DRAKE: True, EXTENDER: False}
        service, repo, _ = _make_service(
            stock={DRAKE: 20, DCU: 40, EXTENDER: 36}, sde_repo=sde
        )
        repo.get_all_targets.return_value.loc[1, "ship_target"] = 30
        hit = service.get_hit_list(service.get_fit_requirements(), 14, fit_ids=[2])

        hull = filter_items(hit.items, ["Ship"], "Drake", "buildable", [DRAKE], "understocked")
        hull = apply_show_filter(hull, "target")
        breakdown = build_fit_breakdown(hit.fits, hull, service.get_fit_doctrines([2]))
        assert breakdown["fits_supplied"].tolist() == [20]
        assert _ship_labels(breakdown).tolist() == ["Drake (12)"]
        assert hit.fits["fits_available"].tolist() == [12, 12, 12]

    def test_shared_item_retains_separate_uncapped_fit_counts_with_equivalents(self):
        equivalents = MagicMock()
        equivalents.get_type_ids_with_equivalents.return_value = {DCU}
        equivalents.get_aggregated_stock.return_value = {DCU: 40}
        service, _, _ = _make_service(
            stock={HURRICANE: 25, PASTE: 5000, DCU: 1, DRAKE: 50, EXTENDER: 124},
            equivalents_service=equivalents,
        )
        hit = service.get_hit_list(service.get_fit_requirements(), 14)
        selected = hit.items[hit.items["type_id"] == DCU]
        rows = build_fit_breakdown(hit.fits, selected, service.get_fit_doctrines([1, 2]))
        assert rows.set_index("fit_id")["fits_available"].to_dict() == {1: 25, 2: 40}
        assert rows["ship_target"].tolist() == [100, 10]
        assert rows["fits_supplied"].tolist() == [40, 40]

    @pytest.mark.parametrize("invalid", [None, "unknown", float("inf"), -1, 0.5])
    def test_invalid_stock_is_not_a_zero_fit_bottleneck(self, invalid):
        service, _, _ = _make_service(stock={DRAKE: 20, EXTENDER: invalid, DCU: 40})
        with pytest.raises(HitListUnavailable):
            service.get_hit_list(service.get_fit_requirements(), 14, fit_ids=[2])

    def test_missing_required_item_cannot_be_skipped_when_counting_fits(self):
        requirements = _requirements()
        items = build_hit_list(requirements, {DRAKE: 20, DCU: 40}, {}, 14)
        assert build_fit_supply(requirements, items)["fits_available"].eq(0).all()
        with pytest.raises(HitListUnavailable):
            build_fit_supply(requirements, items[items["type_id"] != EXTENDER])

    def test_hit_list_for_every_fit(self):
        service, _, _ = _make_service()

        hit_list = service.get_hit_list(service.get_fit_requirements(), 14)
        items = _by_type(hit_list.items)

        assert hit_list.sales_known is True
        assert len(items) == 5
        assert items.loc[DCU, "need_target"] == 60
        assert items.loc[DCU, "need_coverage"] == 0
        assert items.loc[PASTE, "need_target"] == 3800

    def test_fit_scope_recomputes_the_target(self):
        service, _, _ = _make_service()

        hit_list = service.get_hit_list(service.get_fit_requirements(), 14, fit_ids=[2])
        items = _by_type(hit_list.items)

        # Only the Drake fit is in view: its 10 Damage Controls are covered.
        assert set(items.index) == {DRAKE, DCU, EXTENDER}
        assert items.loc[DCU, "target_qty"] == 10
        assert items.loc[DCU, "need_target"] == 0
        assert set(hit_list.fits["fit_id"]) == {2}

    def test_every_scope_reads_sales_for_the_same_type_ids(self):
        service, _, market_repo = _make_service()
        requirements = service.get_fit_requirements()

        service.get_hit_list(requirements, 14)
        service.get_hit_list(requirements, 14, fit_ids=[2])

        calls = [call.args[0] for call in market_repo.get_30day_volume_metrics.call_args_list]
        assert calls[0] == calls[1] == sorted({HURRICANE, DRAKE, DCU, PASTE, EXTENDER})

    def test_unreadable_stock_raises_instead_of_reporting_full_shortfall(self):
        service, _, market_repo = _make_service()
        market_repo.get_all_stats.return_value = pd.DataFrame()

        with pytest.raises(HitListUnavailable):
            service.get_hit_list(service.get_fit_requirements(), 14)

    def test_failed_stock_read_raises_hit_list_unavailable(self):
        """The page catches HitListUnavailable only: any other error is a traceback."""
        service, _, market_repo = _make_service()
        market_repo.get_all_stats.side_effect = RuntimeError("database disk image is malformed")

        with pytest.raises(HitListUnavailable):
            service.get_hit_list(service.get_fit_requirements(), 14)

    def test_unavailable_sales_are_flagged_and_left_empty(self):
        service, _, _ = _make_service(avg_daily={})

        hit_list = service.get_hit_list(service.get_fit_requirements(), 14)

        assert hit_list.sales_known is False
        assert hit_list.items["need_coverage"].isna().all()
        assert _by_type(hit_list.items).loc[DCU, "need_max"] == 60

    def test_no_fits_returns_empty_hit_list(self):
        service, doctrine_repo, market_repo = _make_service()
        doctrine_repo.get_all_fits.return_value = pd.DataFrame()

        hit_list = service.get_hit_list(service.get_fit_requirements(), 14)

        assert hit_list.items.empty
        assert list(hit_list.items.columns) == HIT_LIST_COLUMNS
        market_repo.get_all_stats.assert_not_called()

    def test_equivalent_modules_add_to_stock(self):
        equivalents = MagicMock()
        equivalents.get_type_ids_with_equivalents.return_value = {DCU, 99999}
        equivalents.get_aggregated_stock.return_value = {DCU: 95}
        service, _, _ = _make_service(equivalents_service=equivalents)

        hit_list = service.get_hit_list(service.get_fit_requirements(), 14)

        equivalents.get_aggregated_stock.assert_called_once_with([DCU])
        assert _by_type(hit_list.items).loc[DCU, "stock"] == 95
        assert _by_type(hit_list.items).loc[DCU, "need_target"] == 5

    def test_equivalents_failure_keeps_the_items_own_stock(self):
        equivalents = MagicMock()
        equivalents.get_type_ids_with_equivalents.side_effect = RuntimeError("db down")
        service, _, _ = _make_service(equivalents_service=equivalents)

        hit_list = service.get_hit_list(service.get_fit_requirements(), 14)

        assert _by_type(hit_list.items).loc[DCU, "stock"] == 40

    def test_buildable_flags_read_from_the_sde(self):
        sde_repo = MagicMock()
        sde_repo.get_buildable_flags.return_value = {DCU: True, PASTE: False}
        service, _, _ = _make_service(sde_repo=sde_repo)

        hit_list = service.get_hit_list(service.get_fit_requirements(), 14)
        items = _by_type(hit_list.items)

        assert hit_list.buildable_known is True
        assert bool(items.loc[DCU, "is_buildable"]) is True
        assert bool(items.loc[PASTE, "is_buildable"]) is False

    @pytest.mark.parametrize(
        "configure",
        [
            lambda repo: setattr(
                repo.get_buildable_flags, "side_effect", RuntimeError("no such column")
            ),
            lambda repo: setattr(repo.get_buildable_flags, "return_value", {}),
        ],
        ids=["read fails", "no flags returned"],
    )
    def test_unavailable_buildable_flags_are_flagged_and_left_empty(self, configure):
        sde_repo = MagicMock()
        configure(sde_repo)
        service, _, _ = _make_service(sde_repo=sde_repo)

        hit_list = service.get_hit_list(service.get_fit_requirements(), 14)

        assert hit_list.buildable_known is False
        assert hit_list.items["is_buildable"].isna().all()
        # The rest of the hit list is unaffected.
        assert _by_type(hit_list.items).loc[DCU, "need_target"] == 60

    def test_no_sde_repository_means_buildable_flags_are_unknown(self):
        service, _, _ = _make_service()

        hit_list = service.get_hit_list(service.get_fit_requirements(), 14)

        assert hit_list.buildable_known is False

    def test_localized_names_applied_to_items(self):
        sde_repo = MagicMock()
        sde_repo.get_buildable_flags.return_value = {}
        with patch(
            "services.type_name_localization.get_localized_name_map",
            return_value={DCU: "损伤控制 II"},
        ):
            service, _, _ = _make_service(sde_repo=sde_repo)
            hit_list = service.get_hit_list(
                service.get_fit_requirements(), 14, language_code="zh"
            )

        assert _by_type(hit_list.items).loc[DCU, "type_name"] == "损伤控制 II"


class TestGetFitDoctrines:
    def _service(self, rows) -> HitListService:
        doctrine_repo = MagicMock()
        doctrine_repo.get_fit_doctrines.return_value = pd.DataFrame(
            rows, columns=["fit_id", "doctrine_id", "doctrine_name", "friendly_name"]
        )
        return HitListService(doctrine_repo, MagicMock())

    def test_label_prefers_friendly_name(self):
        service = self._service(
            [
                (1, 10, "SUBS - WC Hurricane", "Hurricane"),
                (2, 11, "WC Ferox", None),
                (3, 12, "WC Moa", ""),
            ]
        )

        labels = service.get_fit_doctrines([1, 2, 3]).set_index("fit_id")["doctrine_label"]

        assert labels.to_dict() == {1: "Hurricane", 2: "WC Ferox", 3: "WC Moa"}

    def test_only_requested_fits_are_returned(self):
        service = self._service([(1, 10, "A", None), (9, 10, "A", None)])

        assert service.get_fit_doctrines([1])["fit_id"].tolist() == [1]

    def test_doctrine_id_with_two_names_gets_one_label(self):
        service = self._service([(1, 10, "Old name", None), (2, 10, "New name", None)])

        doctrines = service.get_fit_doctrines([1, 2])

        assert doctrines["doctrine_label"].nunique() == 1
        assert len(doctrines) == 2

    def test_failed_read_returns_empty_frame(self):
        service = self._service([])

        doctrines = service.get_fit_doctrines([1])

        assert doctrines.empty
        assert list(doctrines.columns) == ["fit_id", "doctrine_id", "doctrine_label"]


# =============================================================================
# Repository read
# =============================================================================

class TestRepositoryFitDoctrines:
    def test_failed_read_returns_empty_frame_with_columns(self):
        from repositories.doctrine_repo import FIT_DOCTRINE_COLUMNS, DoctrineRepository

        db = MagicMock()
        db.alias = "wcmkttest"
        repo = DoctrineRepository(db)

        with patch(
            "repositories.doctrine_repo.get_fit_doctrines_with_cache",
            side_effect=RuntimeError("no such table"),
        ):
            df = repo.get_fit_doctrines()

        assert df.empty
        assert list(df.columns) == FIT_DOCTRINE_COLUMNS


# =============================================================================
# Settings
# =============================================================================

def _settings_service_with(settings: dict):
    from settings_service import SettingsService

    # SettingsService caches one process-wide dict; bypass it to test a given file.
    service = SettingsService.__new__(SettingsService)
    service.settings = settings
    return service


class TestHitListSettings:
    def test_committed_settings_are_valid(self):
        """The Hit List page reads these at import and does not catch a bad value."""
        import tomllib
        from pathlib import Path

        settings_path = Path(__file__).resolve().parent.parent / "settings.toml"
        with open(settings_path, "rb") as f:
            settings = tomllib.load(f)

        options, default = _settings_service_with(settings).hit_list_coverage_days

        assert default == 14
        assert default in options

    def test_defaults_without_a_hit_list_section(self):
        assert _settings_service_with({}).hit_list_coverage_days == ((7, 14, 30), 14)

    @pytest.mark.parametrize(
        "config",
        [
            {"coverage_day_options": [7, 30], "default_coverage_days": 14},
            {"coverage_day_options": [], "default_coverage_days": 14},
            {"coverage_day_options": [0, 14], "default_coverage_days": 14},
        ],
    )
    def test_invalid_options_are_rejected(self, config):
        with pytest.raises(ValueError):
            _settings_service_with({"hit_list": config}).hit_list_coverage_days


# =============================================================================
# Page helpers
# =============================================================================

@pytest.fixture
def page_items() -> pd.DataFrame:
    stock = {HURRICANE: 100, DRAKE: 10, DCU: 40, PASTE: 6000, EXTENDER: 30}
    avg_daily = {PASTE: 500.0, EXTENDER: 1.0}
    return build_hit_list(_requirements(), stock, avg_daily, 14)


class TestPageHelpers:
    def test_used_in_keeps_distinct_counts_for_the_same_ship(self):
        from pages.hit_list import _ships_by_item

        fits = pd.DataFrame({
            "type_id": [DCU] * 4,
            "ship_name": ["Drake", "Drake", "Drake", "Hurricane"],
            "required_qty": [10, 30, 20, 5],
            "fits_available": pd.array([0, 12, 12, pd.NA], dtype="Int64"),
        })
        assert _ships_by_item(fits)[DCU] == ["Drake (12)", "Drake (0)", "Hurricane"]

    def test_urgency_matches_the_configured_icons_and_excludes_unknown(self, page_items):
        from pages.hit_list import STOCK_BANDS, _status_icons, filter_items

        items = page_items.assign(
            target_pct=[0, STOCK_BANDS.critical, STOCK_BANDS.lower, 150, None]
        )
        for band, indices in (("critical", [0]), ("understocked", [1]), ("healthy", [2, 3])):
            visible = filter_items(items, [], "", urgency=band)
            assert visible.index.tolist() == indices
            assert _status_icons(visible["target_pct"]).eq(STOCK_BANDS.icons[band]).all()
        assert filter_items(items, [], "", urgency="all").equals(items)

    def test_buy_preview_and_both_exports_toggle_together(self, page_items):
        from io import StringIO

        from pages.hit_list import build_export_csv, build_multibuy, build_shopping_list

        for basis, quantity in (("max", 1000), ("target", 0), ("max", 1000)):
            preview = with_buy_quantities(page_items, basis)
            assert preview["type_id"].equals(page_items["type_id"])
            assert _by_type(preview).at[PASTE, "buy_qty"] == quantity
            shopping = build_shopping_list(preview)
            csv = pd.read_csv(StringIO(build_export_csv(shopping, sales_known=True)))
            assert csv["buy_qty"].gt(0).all()
            assert _by_type(csv)["buy_qty"].to_dict() == _by_type(shopping)["buy_qty"].to_dict()
            assert (PASTE in csv["type_id"].values) == bool(quantity)
            assert ("Nanite Repair Paste\t1000" in build_multibuy(shopping)) == bool(quantity)

    def test_item_picks_intersect_other_filters_and_limit_exports(self, page_items):
        from pages.hit_list import (
            build_export_csv, build_multibuy, build_shopping_list, filter_items,
        )

        picks = [DCU, DRAKE]
        picked = filter_items(page_items, [], "", item_ids=picks)
        assert set(picked["type_id"]) == set(picks)
        assert filter_items(page_items, ["Ship"], "", item_ids=picks)["type_id"].tolist() == [DRAKE]
        assert filter_items(page_items, [], "paste", item_ids=picks).empty
        assert filter_items(page_items, [], "", item_ids=[]).equals(page_items)

        shopping = build_shopping_list(with_buy_quantities(picked, "max"))
        assert build_multibuy(shopping) == "Damage Control II\t60"
        assert "Nanite Repair Paste" not in build_export_csv(shopping, sales_known=True)

    def test_quantity_columns_are_grouped_and_only_selected_is_bold(self, page_items):
        import json

        from streamlit.testing.v1 import AppTest

        def render():
            import streamlit as st

            from pages.hit_list import _render_items_table

            view = st.session_state["items"]
            _render_items_table(view, st.session_state["fits"], 14, True, "en")

        app = AppTest.from_function(render)
        app.session_state["fits"] = build_fit_supply(_requirements(), page_items)
        app.session_state["items"] = with_buy_quantities(page_items, "max")
        app.run()
        assert not app.exception
        table = app.dataframe[0]
        displayed = _by_type(table.value)
        assert "fit_counts" not in displayed
        assert list(displayed.at[DCU, "ships"]) == ["Hurricane (40)", "Drake (10)"]
        assert list(displayed.at[PASTE, "ships"]) == ["Hurricane (40)"]
        assert displayed.at[PASTE, "buy_qty"] == 1000
        assert pd.isna(displayed.at[HURRICANE, "buy_qty"])
        assert pd.api.types.is_integer_dtype(displayed["buy_qty"])
        need = displayed["need_target"]
        assert pd.api.types.is_integer_dtype(need)
        assert need.loc[DCU] == 60
        assert pd.isna(need.loc[PASTE])
        order = list(table.proto.column_order)
        assert order[-4:] == ["need_target", "need_coverage", "buy_qty", "ships"]
        group = order[-4:-1]
        config = json.loads(table.proto.columns)
        assert [config[key]["label"] for key in group] == ["To target", "14-day cover", "Selected"]

        # Styler selectors use the original DataFrame positions, before column_order.
        rules = table.proto.arrow_data.styler.styles.splitlines()
        for key in group:
            selector = f"_row0_col{table.value.columns.get_loc(key)}"
            rule = next(rule for rule in rules if selector in rule)
            assert "background-color:" in rule
            assert ("font-weight: bold" in rule) == (key == "buy_qty")

    def test_filter_items_by_category_and_literal_search_text(self, page_items):
        from pages.hit_list import filter_items

        assert set(filter_items(page_items, ["Ship"], "")["type_id"]) == {HURRICANE, DRAKE}
        assert filter_items(page_items, [], "control")["type_id"].tolist() == [DCU]
        # The search text is literal, not a regular expression.
        assert filter_items(page_items, [], "(").empty
        assert len(filter_items(page_items, [], "")) == len(page_items)

    def test_source_filter_splits_buildable_from_faction_meta(self):
        from pages.hit_list import filter_items

        # The Drake has no flag: it is in neither group.
        flags = {HURRICANE: True, DCU: True, EXTENDER: True, PASTE: False}
        items = build_hit_list(_requirements(), {}, {}, 14, flags)

        def kept(source):
            return set(filter_items(items, [], "", source)["type_id"])

        assert kept("buildable") == {HURRICANE, DCU, EXTENDER}
        assert kept("faction_meta") == {PASTE}
        assert kept("all") == {HURRICANE, DRAKE, DCU, EXTENDER, PASTE}

    def test_show_filter_keeps_rows_with_the_chosen_need(self, page_items):
        from pages.hit_list import apply_show_filter

        assert set(apply_show_filter(page_items, "target")["type_id"]) == {DCU}
        assert set(apply_show_filter(page_items, "coverage")["type_id"]) == {PASTE}
        assert set(apply_show_filter(page_items, "needs")["type_id"]) == {DCU, PASTE}
        assert len(apply_show_filter(page_items, "all")) == len(page_items)

    def test_show_filter_with_unknown_sales_keeps_no_coverage_rows(self):
        from pages.hit_list import apply_show_filter

        items = build_hit_list(_requirements(), {DCU: 40}, None, 14)

        assert apply_show_filter(items, "coverage").empty

    def test_shopping_list_quantity_follows_the_basis(self, page_items):
        from pages.hit_list import build_shopping_list

        def quantities(basis):
            preview = with_buy_quantities(page_items, basis)
            return build_shopping_list(preview).set_index("type_id")["buy_qty"].to_dict()

        assert quantities("target") == {DCU: 60}
        assert quantities("coverage") == {PASTE: 1000}
        assert quantities("max") == {DCU: 60, PASTE: 1000}

    def test_multibuy_is_name_tab_quantity_per_line(self, page_items):
        from pages.hit_list import build_multibuy, build_shopping_list

        multibuy = build_multibuy(build_shopping_list(with_buy_quantities(page_items, "max")))

        assert multibuy.split("\n") == ["Damage Control II\t60", "Nanite Repair Paste\t1000"]

    def test_export_csv_joins_ships_and_omits_unknown_coverage(self, page_items):
        from pages.hit_list import build_export_csv, build_shopping_list

        shopping = build_shopping_list(with_buy_quantities(page_items, "max"))

        with_sales = build_export_csv(shopping, sales_known=True)
        without_sales = build_export_csv(shopping, sales_known=False)

        assert "Hurricane; Drake" in with_sales
        assert "need_coverage" in with_sales.splitlines()[0]
        assert "need_coverage" not in without_sales.splitlines()[0]
        assert "days_remaining" not in without_sales.splitlines()[0]

    def test_every_translation_key_the_page_uses_exists_in_english(self):
        import re
        from pathlib import Path

        from pages.hit_list import BASIS_COLUMNS, SHOW_COLUMNS, SOURCE_FLAGS
        from ui.i18n import TRANSLATIONS

        root = Path(__file__).resolve().parent.parent
        source = (root / "pages" / "hit_list.py").read_text() + (
            root / "ui" / "column_definitions.py"
        ).read_text()
        keys = set(re.findall(r'"(hit_list\.[a-z_0-9]+)"', source))
        keys.discard("hit_list.log")  # the page's log file name
        # Keys the page builds with f-strings.
        keys |= {f"hit_list.basis_{basis}" for basis in BASIS_COLUMNS}
        keys |= {f"hit_list.show_{show}" for show in (*SHOW_COLUMNS, "all")}
        keys |= {f"hit_list.source_{source}" for source in ("all", *SOURCE_FLAGS)}
        keys |= {"hit_list.shopping_scope_selected", "hit_list.shopping_scope_all"}
        for metric in ("items", "below_target", "under_coverage", "out_of_stock"):
            keys |= {f"hit_list.metric_{metric}", f"hit_list.metric_{metric}_help"}

        english = TRANSLATIONS["en"]
        assert sorted(key for key in keys if key not in english) == []
        # And no English hit_list key is left unused.
        defined = {key for key in english if key.startswith("hit_list.")}
        assert sorted(defined - keys) == []
        assert "nav.page.hit_list" in english


@pytest.fixture
def hit_list_page():
    from types import SimpleNamespace

    from streamlit.testing.v1 import AppTest

    from pages import hit_list

    sde = MagicMock()
    sde.get_buildable_flags.return_value = {DRAKE: True, EXTENDER: True, DCU: True}
    service, repo, market = _make_service(
        stock={DRAKE: 8, EXTENDER: 36, DCU: 40, PASTE: 6000, HURRICANE: 10},
        avg_daily={PASTE: 500.0}, sde_repo=sde,
    )
    repo.get_fit_doctrines.return_value = pd.DataFrame(
        [dict(fit_id=2, doctrine_id=10, doctrine_name="Drakes", friendly_name=None)]
    )

    def render():
        from pages.hit_list import main

        main()

    with patch.multiple(
        hit_list,
        get_active_language=lambda: "en",
        render_market_selector=lambda: SimpleNamespace(name="Demo", database_alias="demo"),
        ensure_active_market_fresh=lambda alias: True,
        get_hit_list_service=lambda: service,
        display_sync_status=lambda **kwargs: None,
        render_legal_notice=lambda: None,
    ):
        yield AppTest.from_function(render), market


def test_show_changes_caption_but_preserves_metrics(hit_list_page):
    app, _ = hit_list_page
    app.run()
    assert not app.exception
    metrics = [card.value for card in app.metric]
    assert "Showing 4 of 5" in app.caption[0].value
    app.get_by_key("hit_list_show").set_value("target").run()
    assert not app.exception
    assert "Below target · Showing 3 of 5" in app.caption[0].value
    assert [card.value for card in app.metric] == metrics


def test_clear_item_filters_preserves_scope_and_days(hit_list_page):
    app, _ = hit_list_page
    app.run()
    app.get_by_key("hit_list_doctrine_id").select(10)
    app.get_by_key("hit_list_fit_id").select(2)
    app.get_by_key("hit_list_coverage_days").set_value(7)
    app.run()
    app.get_by_key("hit_list_item_ids").select(DRAKE)
    app.get_by_key("hit_list_search").set_value("paste")
    app.get_by_key("hit_list_categories").set_value(["Ship"])
    app.get_by_key("hit_list_source").set_value("buildable")
    app.get_by_key("hit_list_urgency").set_value("healthy")
    app.get_by_key("hit_list_show").set_value("target")
    app.run()
    assert not app.exception
    assert not app.dataframe
    app.button[0].click().run()
    assert not app.exception
    for key, value in {
        "item_ids": [], "search": "", "categories": [], "source": "all",
        "urgency": "all", "show": "all", "doctrine_id": 10, "fit_id": 2, "coverage_days": 7,
    }.items():
        assert app.get_by_key(f"hit_list_{key}").value == value
    assert set(app.dataframe[0].value["type_id"]) == {DRAKE, DCU, EXTENDER}


def test_sales_failure_switches_preview_and_shopping_list_to_target(hit_list_page):
    app, market = hit_list_page
    app.run()
    app.get_by_key("hit_list_show").set_value("coverage")
    app.get_by_key("hit_list_basis").set_value("coverage").run()
    assert "Nanite Repair Paste\t1000" in app.code[0].value
    market.get_30day_volume_metrics.side_effect = RuntimeError("read failed")
    app.run()
    assert not app.exception
    assert app.warning
    assert "hit_list_basis" not in app.session_state
    assert app.get_by_key("hit_list_show").value == "needs"
    assert "Nanite Repair Paste" not in app.code[0].value
    order = list(app.dataframe[0].proto.column_order)
    assert "need_coverage" not in order
    assert order[-3:] == ["need_target", "buy_qty", "ships"]
    table = app.dataframe[0].value
    assert table["buy_qty"].equals(table["need_target"])
