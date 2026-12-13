"""Hit List Service.

Builds the doctrine hit list: for each item used by the active hub's doctrine
fits, the quantity needed to reach the doctrine target and the quantity needed
to cover a number of days of sales.

No Streamlit imports - pure business logic.
"""

from dataclasses import dataclass
import numpy as np
import pandas as pd

from logging_config import setup_logging
from services.type_name_localization import apply_localized_type_names

logger = setup_logging(__name__, log_file="hit_list_service.log")


# =============================================================================
# Constants
# =============================================================================

# One row per (fit, item).
FIT_REQUIREMENT_COLUMNS = [
    "type_id",
    "type_name",
    "category_name",
    "group_name",
    "fit_id",
    "fit_name",
    "ship_id",
    "ship_name",
    "fit_qty",
    "ship_target",
    "required_qty",
]

# One row per item.
HIT_LIST_COLUMNS = [
    "type_id",
    "type_name",
    "category_name",
    "group_name",
    "stock",
    "target_qty",
    "target_pct",
    "need_target",
    "days_remaining",
    "need_coverage",
    "need_max",
    "ships",
    "fit_count",
    "is_buildable",
]

FIT_DOCTRINE_LABEL_COLUMNS = ["fit_id", "doctrine_id", "doctrine_label"]

BASIS_COLUMNS = {"max": "need_max", "target": "need_target", "coverage": "need_coverage"}

# One row per (item, fit), for the fits behind selected items.
FIT_BREAKDOWN_COLUMNS = [
    "type_id",
    "type_name",
    "ship_id",
    "ship_name",
    "fit_id",
    "fit_name",
    "fits_available",
    "doctrines",
    "fit_qty",
    "ship_target",
    "required_qty",
    "fits_supplied",
    "cover_pct",
]


class HitListUnavailable(RuntimeError):
    """Local stock could not be read, so no shortfall can be stated."""


@dataclass(frozen=True)
class HitList:
    """The hit list for one scope of fits.

    Attributes:
        items: One row per item (HIT_LIST_COLUMNS), most urgent first.
        fits: Requirements with per-item and complete fit counts for this scope.
        sales_known: False when 30-day sales could not be read. The coverage
            columns (days_remaining, need_coverage) are then empty, not zero.
        buildable_known: False when the SDE ``is_buildable`` flags could not
            be read. The is_buildable column is then empty, not False.
    """

    items: pd.DataFrame
    fits: pd.DataFrame
    sales_known: bool
    buildable_known: bool


# =============================================================================
# Pure helpers
# =============================================================================

def build_fit_requirements(fits_df: pd.DataFrame, targets_df: pd.DataFrame) -> pd.DataFrame:
    """Join doctrine fit rows to ship targets: one row per (fit, item).

    ``required_qty`` is ``fit_qty × ship_target``: the units of the item needed
    to field the fit's target number of ships. A fit with no ship_targets row
    has no target and contributes no rows, matching
    ``get_target_quantities_with_cache``.
    """
    fit_columns = [
        "fit_id", "type_id", "type_name", "category_name", "group_name",
        "ship_id", "ship_name", "fit_qty",
    ]
    target_columns = ["fit_id", "fit_name", "ship_target"]
    if (
        fits_df.empty
        or targets_df.empty
        or not set(fit_columns) <= set(fits_df.columns)
        or not set(target_columns) <= set(targets_df.columns)
    ):
        return pd.DataFrame(columns=FIT_REQUIREMENT_COLUMNS)

    merged = fits_df[fit_columns].merge(targets_df[target_columns], on="fit_id", how="inner")
    numeric = ["type_id", "fit_id", "ship_id", "fit_qty", "ship_target"]
    merged[numeric] = merged[numeric].apply(pd.to_numeric, errors="coerce")
    merged = merged.dropna(subset=numeric)
    merged[numeric] = merged[numeric].astype(int)
    merged["required_qty"] = merged["fit_qty"] * merged["ship_target"]
    return merged[FIT_REQUIREMENT_COLUMNS].reset_index(drop=True)


def group_ships_by_item(ranked: pd.DataFrame) -> dict[int, list[str]]:
    """Keep distinct ship labels per item in the order of the ranked requirements."""
    rows = ranked.drop_duplicates(["type_id", "ship_name"])
    ships: dict[int, list[str]] = {}
    for type_id, name in zip(rows["type_id"].tolist(), rows["ship_name"].tolist()):
        ships.setdefault(type_id, []).append(name)
    return ships


def build_hit_list(
    requirements: pd.DataFrame,
    stock_by_type: dict[int, int],
    avg_daily_by_type: dict[int, float] | None,
    coverage_days: int,
    buildable_by_type: dict[int, bool] | None = None,
) -> pd.DataFrame:
    """Collapse fit requirements to one row per item with both shortfalls.

    - ``target_qty``: the largest ``required_qty`` among the given fits. Fits
      draw on the same market stock, so the largest requirement is the target.
    - ``need_target``: units missing to reach ``target_qty``.
    - ``need_coverage``: units missing to hold ``coverage_days`` of sales at
      the 30-day average daily volume.
    - ``need_max``: the larger of the two.
    - ``ships``: ships whose fits use the item, largest requirement first.

    An item absent from ``stock_by_type`` has no sell orders: stock 0.
    ``avg_daily_by_type=None`` means sales are unknown: ``days_remaining`` and
    ``need_coverage`` are empty and ``need_max`` equals ``need_target``.
    ``is_buildable`` is empty for an item absent from ``buildable_by_type``,
    and for every item when it is None.
    """
    if requirements.empty:
        return pd.DataFrame(columns=HIT_LIST_COLUMNS)

    ranked = requirements.sort_values("required_qty", ascending=False, kind="stable")
    # Aggregate numbers only and take the names from each item's first row:
    # grouped string aggregation dominated this function's run time.
    items = ranked.drop_duplicates("type_id")[
        ["type_id", "type_name", "category_name", "group_name"]
    ].set_index("type_id")
    by_item = ranked.groupby("type_id", sort=False)
    items["target_qty"] = by_item["required_qty"].max()
    items["fit_count"] = by_item["fit_id"].nunique()
    items["ships"] = items.index.map(group_ships_by_item(ranked))
    items = items.reset_index()

    stock = items["type_id"].map(stock_by_type).fillna(0).astype(int)
    target = items["target_qty"]
    items["stock"] = stock
    items["need_target"] = (target - stock).clip(lower=0)
    items["target_pct"] = stock / target.where(target > 0) * 100

    if avg_daily_by_type is None:
        items["days_remaining"] = np.nan
        items["need_coverage"] = pd.array([pd.NA] * len(items), dtype="Int64")
        items["need_max"] = items["need_target"].astype("Int64")
    else:
        avg_daily = items["type_id"].map(avg_daily_by_type).fillna(0.0).astype(float)
        items["days_remaining"] = stock / avg_daily.where(avg_daily > 0)
        # Round before ceil: 15/30*14 is 7.000000000000001 in floating point.
        wanted = np.ceil((avg_daily * coverage_days).round(6))
        items["need_coverage"] = (wanted - stock).clip(lower=0).astype("Int64")
        items["need_max"] = items[["need_target", "need_coverage"]].max(axis=1).astype("Int64")

    items["is_buildable"] = items["type_id"].map(buildable_by_type or {}).astype("boolean")

    items = items.sort_values(
        ["target_pct", "need_max"], ascending=[True, False], na_position="last", kind="stable"
    )
    return items[HIT_LIST_COLUMNS].reset_index(drop=True)


def build_fit_supply(requirements: pd.DataFrame, items: pd.DataFrame) -> pd.DataFrame:
    """Count complete fits before filtering items, using the same stock as the table."""
    stock = requirements["type_id"].map(items.set_index("type_id")["stock"])
    if stock.isna().any():
        raise HitListUnavailable("Missing stock for a required fit item")

    qty = requirements["fit_qty"]
    supplied = stock.astype("Int64") // qty.where(qty > 0).astype("Int64")
    # Each fit can draw independently on shared stock. Its least supplied
    # requirement limits the count, even when that item is hidden later.
    available = supplied.groupby(requirements["fit_id"]).transform("min")
    return requirements.assign(fits_supplied=supplied, fits_available=available)


def with_buy_quantities(items: pd.DataFrame, basis: str) -> pd.DataFrame:
    """Keep all rows in order and attach the quantity used for both exports."""
    return items.assign(buy_qty=items[BASIS_COLUMNS[basis]].astype("Int64"))


def build_fit_breakdown(
    fits: pd.DataFrame,
    items: pd.DataFrame,
    fit_doctrines: pd.DataFrame,
) -> pd.DataFrame:
    """List every fit that uses the given items, with how far stock goes.

    - ``fits_supplied``: how many of the fit the item's stock can supply
      (``stock // fit_qty``).
    - ``cover_pct``: ``fits_supplied`` as a percent of ``ship_target``, capped
      at 100. Empty when the fit's target is 0.
    - ``doctrines``: the fit's doctrine labels, comma-separated.

    ``fits`` comes from ``build_fit_supply()`` for the full scope. ``items`` supplies
    the selected rows, their displayed names and order.
    """
    rows = fits[fits["type_id"].isin(items["type_id"])]
    if rows.empty:
        return pd.DataFrame(columns=FIT_BREAKDOWN_COLUMNS)

    item_info = items[["type_id", "type_name"]].reset_index(names="item_order")
    rows = rows.drop(columns=["type_name"]).merge(item_info, on="type_id", how="inner")

    labels = (
        fit_doctrines.sort_values("doctrine_label")
        .groupby("fit_id")["doctrine_label"]
        .agg(", ".join)
    )
    rows["doctrines"] = rows["fit_id"].map(labels).fillna("")

    target = rows["ship_target"].where(rows["ship_target"] > 0)
    rows["cover_pct"] = (rows["fits_supplied"] / target * 100).clip(upper=100)

    rows = rows.sort_values(
        ["item_order", "required_qty"], ascending=[True, False], kind="stable"
    )
    return rows[FIT_BREAKDOWN_COLUMNS].reset_index(drop=True)


# =============================================================================
# Service
# =============================================================================

class HitListService:
    """Combines doctrine fits, ship targets, local stock, and 30-day sales."""

    def __init__(self, doctrine_repo, market_repo, sde_repo=None, equivalents_service=None):
        """
        Args:
            doctrine_repo: DoctrineRepository for the active hub.
            market_repo: MarketRepository for the active hub.
            sde_repo: Optional SDERepository for localized item names and
                the ``is_buildable`` flags.
            equivalents_service: Optional ModuleEquivalentsService. When given,
                an item's stock includes its equivalent modules.
        """
        self._doctrine_repo = doctrine_repo
        self._market_repo = market_repo
        self._sde_repo = sde_repo
        self._equivalents_service = equivalents_service

    def get_fit_requirements(self) -> pd.DataFrame:
        """Fit requirements for every doctrine fit of the active hub."""
        return build_fit_requirements(
            self._doctrine_repo.get_all_fits(),
            self._doctrine_repo.get_all_targets(),
        )

    def get_fit_doctrines(self, fit_ids: list[int]) -> pd.DataFrame:
        """Doctrines of the given fits: fit_id, doctrine_id, doctrine_label.

        A fit in several doctrines has one row per doctrine. The label is the
        doctrine's friendly name when it has one. Empty when the read failed.
        """
        df = self._doctrine_repo.get_fit_doctrines()
        if df.empty:
            return pd.DataFrame(columns=FIT_DOCTRINE_LABEL_COLUMNS)

        df = df[df["fit_id"].isin(fit_ids)].copy()
        friendly = df["friendly_name"].where(df["friendly_name"].astype(bool))
        df["doctrine_label"] = friendly.fillna(df["doctrine_name"])
        # A doctrine_id can carry more than one doctrine_name: show one label.
        df["doctrine_label"] = df.groupby("doctrine_id")["doctrine_label"].transform("first")
        df[["fit_id", "doctrine_id"]] = df[["fit_id", "doctrine_id"]].astype(int)
        return df[FIT_DOCTRINE_LABEL_COLUMNS].drop_duplicates().reset_index(drop=True)

    def get_hit_list(
        self,
        requirements: pd.DataFrame,
        coverage_days: int,
        fit_ids: list[int] | None = None,
        language_code: str = "en",
    ) -> HitList:
        """Build the hit list for ``fit_ids``, or for every fit when None.

        ``requirements`` is the unscoped result of ``get_fit_requirements()``.
        Stock and sales are read for all of its items, so every scope shares
        one cached 30-day volume query.

        Raises:
            HitListUnavailable: local stock could not be read.
        """
        if requirements.empty:
            items = pd.DataFrame(columns=HIT_LIST_COLUMNS)
            fits = requirements.assign(fits_supplied=pd.NA, fits_available=pd.NA)
            return HitList(items, fits, True, True)

        type_ids = sorted(requirements["type_id"].unique().tolist())
        stock_by_type = self._get_stock(type_ids)
        avg_daily_by_type = self._get_avg_daily(type_ids)
        buildable_by_type = self._get_buildable_flags()

        if fit_ids is not None:
            requirements = requirements[requirements["fit_id"].isin(fit_ids)]

        items = build_hit_list(
            requirements, stock_by_type, avg_daily_by_type, coverage_days, buildable_by_type
        )
        if self._sde_repo is not None:
            items = apply_localized_type_names(items, self._sde_repo, language_code, logger)
        return HitList(
            items,
            build_fit_supply(requirements, items).reset_index(drop=True),
            sales_known=avg_daily_by_type is not None,
            buildable_known=buildable_by_type is not None,
        )

    def _get_stock(self, type_ids: list[int]) -> dict[int, int]:
        """Units on sell orders per type_id, including equivalent modules."""
        try:
            stats = self._market_repo.get_all_stats()
        except Exception as e:
            raise HitListUnavailable(f"marketstats read failed: {e}") from e
        if stats.empty or not {"type_id", "total_volume_remain"} <= set(stats.columns):
            raise HitListUnavailable("marketstats returned no stock data")

        ids = pd.to_numeric(stats["type_id"], errors="coerce")
        if ids.isna().any():
            raise HitListUnavailable("Invalid type ID in marketstats")
        remain = pd.to_numeric(stats.set_index(ids)["total_volume_remain"], errors="coerce")
        # A missing sell listing means zero. A listing with unreadable stock
        # must never turn into a zero-fit bottleneck.
        remain = remain[remain.index.isin(type_ids)]
        if remain.isna().any() or (remain < 0).any() or (remain % 1 != 0).any():
            raise HitListUnavailable("Invalid stock in marketstats")
        stock = {int(type_id): int(units) for type_id, units in remain.items()}

        if self._equivalents_service is not None:
            try:
                grouped = sorted(
                    set(type_ids) & self._equivalents_service.get_type_ids_with_equivalents()
                )
                if grouped:
                    stock.update(self._equivalents_service.get_aggregated_stock(grouped))
            except Exception as e:
                # The item's own stock is still correct, so keep it.
                logger.error(f"Failed to add equivalent-module stock: {e}")
        return stock

    def _get_avg_daily(self, type_ids: list[int]) -> dict[int, float] | None:
        """30-day average daily volume per type_id, or None when unavailable."""
        try:
            metrics = self._market_repo.get_30day_volume_metrics(type_ids)
        except Exception as exc:
            logger.error("30-day volume metrics unavailable: %s", exc)
            return None
        if metrics.empty:
            logger.error("30-day volume metrics unavailable: coverage columns left empty")
            return None
        return dict(
            zip(metrics["type_id"].astype(int), metrics["avg_volume_30d"].astype(float))
        )

    def _get_buildable_flags(self) -> dict[int, bool] | None:
        """SDE ``is_buildable`` per type_id, or None when unavailable."""
        if self._sde_repo is None:
            return None
        try:
            flags = self._sde_repo.get_buildable_flags()
        except Exception as e:
            logger.error(f"is_buildable flags unavailable: buildable filter hidden: {e}")
            return None
        if not flags:
            logger.error("SDE returned no is_buildable flags: buildable filter hidden")
            return None
        return flags


# =============================================================================
# Factory Function
# =============================================================================

def get_hit_list_service() -> HitListService:
    """Get or create the HitListService for the active market hub."""

    def _create() -> HitListService:
        from repositories.doctrine_repo import get_doctrine_repository
        from repositories.market_repo import get_market_repository
        from repositories.sde_repo import get_sde_repository
        from services.module_equivalents_service import get_module_equivalents_service
        from settings_service import SettingsService

        return HitListService(
            doctrine_repo=get_doctrine_repository(),
            market_repo=get_market_repository(),
            sde_repo=get_sde_repository(),
            equivalents_service=(
                get_module_equivalents_service() if SettingsService().use_equivalents else None
            ),
        )

    try:
        from state import get_service
        from state.market_state import get_active_market_key

        return get_service(f"hit_list_service_{get_active_market_key()}", _create)
    except ImportError:
        return _create()
