"""
Pricer Service

Main orchestration service for the Pricer feature.
Handles parsing, SDE resolution, and price lookups from multiple sources.

Data Flow:
1. Parse user input (EFT or multibuy) -> RawParsedItem list
2. Resolve items in SDE -> ParsedItem list with type_ids
3. Fetch Jita prices (buy + sell) from Fuzzwork/Janice
4. Fetch local 4-HWWF prices from marketorders
5. Combine into PricedItem list and PricerResult
"""

from typing import Optional
import logging
import pandas as pd
from sqlalchemy import bindparam, text

from config import DatabaseConfig
from domain.pricer import (
    FitAvailabilitySummary,
    InputFormat,
    ItemAvailability,
    ParsedItem,
    PricedItem,
    PricerResult,
    LocalPriceData,
)
from services.parser_utils import (
    parse_input,
    RawParsedItem,
)
from repositories.base import BaseRepository
from repositories.doctrine_repo import DoctrineRepository
from repositories.market_orders_repo import MarketOrdersRepository, get_market_orders_repository
from logging_config import setup_logging
import streamlit as st
from domain.converters import get_image_url
from services.price_service import JitaPriceService, get_price_service, PriceResult

logger = setup_logging(__name__, log_file="pricer_service.log")


# =============================================================================
# SDE Lookup Service
# =============================================================================

class SDELookupService:
    """
    Service for resolving item names to type IDs using SDE database.
    """

    def __init__(self, db: DatabaseConfig, logger_instance: Optional[logging.Logger] = None):
        self._db = db
        self._logger = logger_instance or logger

    @staticmethod
    def _row_to_item_data(row) -> dict:
        """Convert an SDE lookup row into the item payload expected by Pricer."""
        return {
            "type_id": row[0],
            "type_name": row[1],
            "group_name": row[2] or "",
            "category_name": row[3] or "",
            "volume": row[4] or 0.0,
        }

    def resolve_item(self, type_name: str) -> Optional[dict]:
        """
        Resolve a single item name to SDE data.

        Args:
            type_name: Item name to look up

        Returns:
            Dict with typeID, typeName, groupName, categoryName, volume
            (repackaged volume when the type has one, since market items trade repackaged)
            or None if not found
        """
        result = self._resolve_name(type_name)
        if result is not None:
            return result

        # Handle truncated leading ', which is commonly treated by spreadsheets as store as text 
        # and dropped when copy pasted from Excel/Google Sheets. 
        name = type_name.strip()
        if "'" in name and not name.startswith("'"):
            self._logger.debug(f"No SDE match for {name!r}; retrying with a leading quote")
            result = self._resolve_name(f"'{name}")
            if result is not None:
                self._logger.debug(
                    f"Resolved {name!r} to {result['type_name']!r} "
                    f"(type_id {result['type_id']}) by restoring its leading quote"
                )
            else:
                self._logger.debug(f"No SDE match for {name!r} with a leading quote either")
            return result
        return None

    def _resolve_name(self, type_name: str) -> Optional[dict]:
        """Exact (English, then localized) lookup, falling back to a prefix match."""
        query = """
            SELECT typeID, typeName, groupName, categoryName,
                   COALESCE(repackagedVolume, volume) AS volume
            FROM sdetypes
            WHERE typeName = :type_name COLLATE NOCASE
            LIMIT 1
        """
        localized_query = """
            SELECT s.typeID, s.typeName, s.groupName, s.categoryName,
                   COALESCE(s.repackagedVolume, s.volume) AS volume
            FROM localizations l
            JOIN sdetypes s ON s.typeID = l.type_id
            WHERE l.type_name = :type_name COLLATE NOCASE
            ORDER BY CASE WHEN l.language = 'en' THEN 0 ELSE 1 END
            LIMIT 1
        """

        try:
            with self._db.engine.connect() as conn:
                params = {"type_name": type_name.strip()}
                result = conn.execute(text(query), params).fetchone()

                if result:
                    return self._row_to_item_data(result)

                result = conn.execute(text(localized_query), params).fetchone()
                if result:
                    return self._row_to_item_data(result)

            # Try fuzzy match if exact match fails
            return self._fuzzy_match(type_name)

        except Exception as e:
            self._logger.error(f"SDE lookup error for '{type_name}': {e}")
            return None

    def _fuzzy_match(self, type_name: str) -> Optional[dict]:
        """Attempt fuzzy matching for item name."""
        # Try with wildcards
        query = """
            SELECT typeID, typeName, groupName, categoryName,
                   COALESCE(repackagedVolume, volume) AS volume
            FROM sdetypes
            WHERE typeName LIKE :pattern COLLATE NOCASE
            ORDER BY LENGTH(typeName)
            LIMIT 1
        """
        localized_query = """
            SELECT s.typeID, s.typeName, s.groupName, s.categoryName,
                   COALESCE(s.repackagedVolume, s.volume) AS volume
            FROM localizations l
            JOIN sdetypes s ON s.typeID = l.type_id
            WHERE l.type_name LIKE :pattern COLLATE NOCASE
            ORDER BY LENGTH(l.type_name)
            LIMIT 1
        """

        try:
            with self._db.engine.connect() as conn:
                params = {"pattern": f"{type_name.strip()}%"}
                # Try exact prefix match first
                result = conn.execute(text(query), params).fetchone()

                if result:
                    self._logger.debug(f"Fuzzy matched '{type_name}' to '{result[1]}'")
                    return self._row_to_item_data(result)

                result = conn.execute(text(localized_query), params).fetchone()
                if result:
                    self._logger.debug(
                        f"Localized fuzzy matched '{type_name}' to '{result[1]}'"
                    )
                    return self._row_to_item_data(result)

        except Exception as e:
            self._logger.error(f"Fuzzy match error: {e}")

        return None


# =============================================================================
# Main Pricer Service
# =============================================================================

class PricerService:
    """
    Main service for the Pricer feature.

    Orchestrates:
    1. Parsing input (EFT or multibuy)
    2. Resolving items in SDE
    3. Fetching Jita prices (buy + sell)
    4. Fetching local 4-HWWF prices
    5. Fetching market stats (avg volume, days remaining)
    6. Fetching doctrine information
    7. Combining into final result
    """

    def __init__(
        self,
        sde_db: DatabaseConfig,
        mkt_db: DatabaseConfig,
        market_repo: MarketOrdersRepository,
        price_service: JitaPriceService,
        logger_instance: Optional[logging.Logger] = None,
        doctrine_repo: Optional[DoctrineRepository] = None,
    ):
        self._sde_lookup = SDELookupService(sde_db, logger_instance)
        self._sde_db = sde_db
        self._mkt_db = mkt_db
        self._market_repo = market_repo
        self._price_service = price_service
        self._doctrine_repo = doctrine_repo
        self._logger = logger_instance or logger

    @classmethod
    def create_default(cls, db_alias: str = None, janice_api_key: str = None) -> "PricerService":
        """
        Factory method to create service with default configuration.

        Args:
            db_alias: Database alias. If None, uses the active market.
            janice_api_key: Janice API key for Jita price fallback.
                If None, attempts to read from st.secrets.
        """
        from settings_service import SettingsService, resolve_db_alias
        db_alias = resolve_db_alias(db_alias)

        sde_db = DatabaseConfig("sde")
        mkt_db = DatabaseConfig(db_alias)
        market_repo = get_market_orders_repository()

        # Fall back to st.secrets if key not provided
        janice_key = janice_api_key
        if janice_key is None:
            try:
                janice_key = st.secrets.janice.api_key
            except Exception:
                logger.warning("Janice API key not found in secrets")

        price_service = get_price_service(
            db_alias=db_alias,
            janice_api_key=janice_key,
            allow_api_fallback=True,
            api_timeout=SettingsService().pricer_fuzzwork_timeout_seconds,
        )

        return cls(
            sde_db, mkt_db, market_repo, price_service,
            doctrine_repo=DoctrineRepository(mkt_db),
        )

    def get_market_stats(self, type_ids: list[int]) -> dict[int, dict]:
        """
        Get market stats (avg_volume, days_remaining) for type IDs.

        Args:
            type_ids: List of EVE type IDs

        Returns:
            Dict mapping type_id to dict with avg_volume and days_remaining
        """
        if not type_ids:
            return {}

        placeholders = ','.join([':id' + str(i) for i in range(len(type_ids))])
        query = f"""
            SELECT type_id, avg_volume, days_remaining, total_volume_remain
            FROM marketstats
            WHERE type_id IN ({placeholders})
        """
        params = {f'id{i}': tid for i, tid in enumerate(type_ids)}

        try:
            with self._mkt_db.engine.connect() as conn:
                df = pd.read_sql_query(text(query), conn, params=params)

            result = {}
            for _, row in df.iterrows():
                type_id = int(row['type_id'])
                avg_vol = float(row['avg_volume']) if pd.notna(row['avg_volume']) else 0.0
                days = float(row['days_remaining']) if pd.notna(row['days_remaining']) else 0.0
                result[type_id] = {
                    'avg_volume': avg_vol,
                    'days_remaining': days,
                    'total_volume_remain': int(row['total_volume_remain']) if pd.notna(row['total_volume_remain']) else 0
                }

            return result

        except Exception as e:
            self._logger.error(f"Error fetching market stats: {e}")
            return {}

    def get_market_type_ids(self, type_ids: list[int]) -> Optional[set[int]]:
        """
        Return the type_ids that have a market group, so can have a Jita price.

        Returns None when the SDE lookup fails; the caller then prices every id.
        """
        if not type_ids:
            return set()
        query = text(
            "SELECT typeID FROM invTypes "
            "WHERE typeID IN :ids AND marketGroupID IS NOT NULL"
        ).bindparams(bindparam("ids", expanding=True))
        try:
            df = BaseRepository(self._sde_db).read_df(query, params={"ids": list(type_ids)})
        except Exception as e:
            self._logger.error(f"Market group lookup failed: {e}")
            return None
        return set(df["typeID"].astype(int))

    def get_doctrine_info(self, type_ids: list[int]) -> dict[int, dict]:
        """
        Get doctrine information for type IDs.

        Args:
            type_ids: List of EVE type IDs

        Returns:
            Dict mapping type_id to dict with is_doctrine and ships list
        """
        if not type_ids:
            return {}

        placeholders = ','.join([':id' + str(i) for i in range(len(type_ids))])
        query = f"""
            SELECT DISTINCT type_id, ship_name, fits_on_mkt
            FROM doctrines
            WHERE type_id IN ({placeholders})
        """
        params = {f'id{i}': tid for i, tid in enumerate(type_ids)}

        try:
            with self._mkt_db.engine.connect() as conn:
                df = pd.read_sql_query(text(query), conn, params=params)

            # Group ships by type_id
            result = {}
            for type_id in type_ids:
                result[type_id] = {'is_doctrine': False, 'ships': []}

            for _, row in df.iterrows():
                type_id = int(row['type_id'])
                ship_name = row['ship_name']
                fits = int(row['fits_on_mkt']) if pd.notna(row['fits_on_mkt']) else 0

                if type_id not in result:
                    result[type_id] = {'is_doctrine': False, 'ships': []}

                result[type_id]['is_doctrine'] = True
                if ship_name and pd.notna(ship_name):
                    result[type_id]['ships'].append(f"{ship_name} ({fits})")

            return result

        except Exception as e:
            self._logger.error(f"Error fetching doctrine info: {e}")
            return {tid: {'is_doctrine': False, 'ships': []} for tid in type_ids}

    def get_target_quantities(self) -> Optional[dict[int, int]]:
        """Map type_id -> doctrine target, MAX(qty per fit * fit target).

        Items in no doctrine fit on the active market are absent. Returns None
        when the lookup failed or no doctrine repository is wired in, so a
        failed lookup does not look like "no item has a target".
        """
        if self._doctrine_repo is None:
            return None
        df = self._doctrine_repo.get_target_quantities_or_none()
        if df is None:
            return None
        df = df.dropna(subset=["type_id", "target_qty"])
        return dict(zip(df["type_id"].astype(int), df["target_qty"].astype(int)))

    def price_input(self, text: str) -> PricerResult:
        """
        Main entry point: parse input and return priced results.

        Args:
            text: User input (EFT fitting or multibuy list)

        Returns:
            PricerResult with priced items and metadata
        """
        if not text or not text.strip():
            return PricerResult(
                parse_errors=["Empty input"],
                input_type=InputFormat.UNKNOWN
            )

        # Step 1: Parse input
        raw_items, input_format, ship_name, fit_name, parse_errors = parse_input(text)

        if not raw_items:
            return PricerResult(
                parse_errors=parse_errors or ["No items found in input"],
                input_type=input_format,
                ship_name=ship_name,
                fit_name=fit_name,
            )

        # Step 2: Resolve items in SDE
        parsed_items = self._resolve_items(raw_items)

        # Separate resolved and unresolved
        resolved = [item for item in parsed_items if item.is_resolved]
        unresolved = [item for item in parsed_items if not item.is_resolved]

        # Add unresolved items to errors
        for item in unresolved:
            parse_errors.append(f"Item not found: {item.type_name}")

        if not resolved:
            return PricerResult(
                parse_errors=parse_errors,
                input_type=input_format,
                ship_name=ship_name,
                fit_name=fit_name,
            )

        # Step 3: Get type IDs for price lookup
        type_ids = [item.type_id for item in resolved if item.type_id]

        # Step 4: Fetch prices. Items with no market group can never have a
        # Jita price, so they skip the lookup (and its Fuzzwork fallback).
        market_type_ids = self.get_market_type_ids(type_ids)
        jita_type_ids = (
            type_ids if market_type_ids is None
            else [tid for tid in type_ids if tid in market_type_ids]
        )
        jita_prices = self._price_service.get_jita_prices(jita_type_ids).prices
        local_prices = self._market_repo.get_local_prices(type_ids)

        # Step 5: Fetch market stats (avg volume, days remaining)
        market_stats = self.get_market_stats(type_ids)

        # Step 6: Fetch doctrine information
        doctrine_info = self.get_doctrine_info(type_ids)
        target_quantities = self.get_target_quantities()

        # Step 7: Combine into PricedItems
        priced_items = []
        failed_jita_type_ids: list[int] = []
        for item in resolved:
            if not item.type_id:
                continue

            # Type assertion: after the check above, item.type_id is guaranteed to be int
            type_id: int = item.type_id

            jita_data = jita_prices.get(type_id, PriceResult.failure_result(type_id, "Not found"))
            has_local_data = type_id in local_prices
            local_data = local_prices.get(type_id, LocalPriceData(type_id=type_id))
            stats = market_stats.get(type_id, {'avg_volume': 0.0, 'days_remaining': 0.0})
            doctrine = doctrine_info.get(type_id, {'is_doctrine': False, 'ships': []})

            if not jita_data.success:
                failed_jita_type_ids.append(type_id)

            category_name = item.category_name
            isship = True if category_name == "Ship" else False

            priced_items.append(PricedItem(
                item=item,
                image_url=get_image_url(type_id, size=64, isship=isship),
                jita_sell=jita_data.sell_price,
                jita_buy=jita_data.buy_price,
                local_sell=local_data.min_sell_price,
                local_buy=local_data.max_buy_price,
                local_sell_volume=local_data.total_sell_volume,
                local_buy_volume=local_data.total_buy_volume,
                avg_daily_volume=stats['avg_volume'],
                days_of_stock=stats['days_remaining'],
                is_doctrine=doctrine['is_doctrine'],
                doctrine_ships=tuple(doctrine['ships']),
                has_local_data=has_local_data,
                target_qty=(target_quantities or {}).get(type_id),
            ))

        self._logger.info(
            f"Priced {len(priced_items)} items "
            f"({input_format.value} format, {len(parse_errors)} errors, "
            f"{len(failed_jita_type_ids)} Jita lookups failed)"
        )
        self._logger.debug(f"Unresolved or unparsed input lines: {parse_errors}")
        self._logger.debug(f"Resolved type_ids with no Jita price: {failed_jita_type_ids}")

        return PricerResult(
            items=priced_items,
            parse_errors=parse_errors,
            input_type=input_format,
            ship_name=ship_name,
            fit_name=fit_name,
            failed_jita_type_ids=tuple(failed_jita_type_ids),
            targets_unavailable=target_quantities is None,
        )

    def _resolve_items(self, raw_items: list[RawParsedItem]) -> list[ParsedItem]:
        """
        Resolve raw parsed items to ParsedItem with SDE data.
        """
        parsed_items = []

        for raw in raw_items:
            sde_data = self._sde_lookup.resolve_item(raw.name)

            if sde_data:
                parsed_items.append(ParsedItem(
                    type_name=raw.name,
                    quantity=raw.quantity,
                    type_id=sde_data["type_id"],
                    resolved_name=sde_data["type_name"],
                    volume=sde_data["volume"],
                    group_name=sde_data["group_name"],
                    category_name=sde_data["category_name"],
                    slot_type=raw.slot_type,
                ))
            else:
                parsed_items.append(ParsedItem(
                    type_name=raw.name,
                    quantity=raw.quantity,
                    parse_error=f"Not found in SDE: {raw.name}",
                ))

        return parsed_items


# =============================================================================
# Fit Availability - pure helper (no Streamlit, no DB)
# =============================================================================

def _empty_fit_availability(result: PricerResult) -> FitAvailabilitySummary:
    return FitAvailabilitySummary(
        fits_available=0,
        items=(),
        total_isk_per_fit=0.0,
        ship_type_id=None,
        ship_name=result.ship_name,
    )


def compute_fit_availability(
    result: PricerResult,
    *,
    aggregated_stock: Optional[dict[int, int]] = None,
    logger_instance: Optional[logging.Logger] = None,
) -> FitAvailabilitySummary:
    """How many copies of this EFT fit are available from current local stock.

    Non-EFT or empty input returns an empty summary. `aggregated_stock` may
    substitute equivalent-faction-module stock while preserving `raw_stock`
    for display. Unpriced items (isk_per_unit == 0) are logged at WARNING via
    the injected logger and excluded from `total_isk_per_fit`; the count is
    surfaced on the summary as `unpriced_item_count` so callers can warn the
    user that the total is partial.
    """
    log = logger_instance or logger

    if result.input_type != InputFormat.EFT or not result.items:
        return _empty_fit_availability(result)

    raw_analyses: list[dict] = []
    for priced in result.items:
        type_id = priced.type_id
        if type_id is None:
            log.warning(
                "Skipping item with no type_id in fit availability calc: %s",
                priced.type_name,
            )
            continue

        qty_per_fit = priced.quantity
        raw_stock = priced.local_sell_volume or 0
        has_aggregated = aggregated_stock is not None and type_id in aggregated_stock
        stock_used = aggregated_stock[type_id] if has_aggregated else raw_stock
        used_equivalents = stock_used > raw_stock
        fits_possible = stock_used // qty_per_fit if qty_per_fit > 0 else 0
        stock_unknown = (not priced.has_local_data) and (not has_aggregated)

        raw_analyses.append({
            "type_id": type_id,
            "type_name": priced.type_name,
            "image_url": priced.image_url,
            "slot_type": priced.item.slot_type,
            "quantity_per_fit": qty_per_fit,
            "raw_stock": raw_stock,
            "stock_used": stock_used,
            "fits_possible": fits_possible,
            "used_equivalents": used_equivalents,
            "isk_per_unit": priced.local_sell,
            "stock_unknown": stock_unknown,
            "target_qty": priced.target_qty,
        })

    if not raw_analyses:
        return _empty_fit_availability(result)

    fits_available = min(a["fits_possible"] for a in raw_analyses)

    items = [
        ItemAvailability(
            type_id=a["type_id"],
            type_name=a["type_name"],
            image_url=a["image_url"],
            slot_type=a["slot_type"],
            quantity_per_fit=a["quantity_per_fit"],
            raw_stock=a["raw_stock"],
            stock_used=a["stock_used"],
            fits_possible=a["fits_possible"],
            used_equivalents=a["used_equivalents"],
            is_bottleneck=(a["fits_possible"] == fits_available),
            isk_per_unit=a["isk_per_unit"],
            stock_unknown=a["stock_unknown"],
            target_qty=a["target_qty"],
        )
        for a in raw_analyses
    ]
    items.sort(key=lambda i: (i.fits_possible, -i.quantity_per_fit))

    total_isk_per_fit = 0.0
    unpriced_item_count = 0
    for i in items:
        if i.isk_per_unit == 0:
            log.warning("Unpriced item excluded from fit ISK total: %s", i.type_name)
            unpriced_item_count += 1
            continue
        total_isk_per_fit += i.quantity_per_fit * i.isk_per_unit

    ship_type_id: Optional[int] = None
    for priced in result.items:
        if priced.item.category_name == "Ship":
            ship_type_id = priced.type_id
            break

    return FitAvailabilitySummary(
        fits_available=fits_available,
        items=tuple(items),
        total_isk_per_fit=total_isk_per_fit,
        ship_type_id=ship_type_id,
        ship_name=result.ship_name,
        unpriced_item_count=unpriced_item_count,
    )


# =============================================================================
# Streamlit Integration
# =============================================================================

def get_pricer_service() -> PricerService:
    """
    Get or create a PricerService instance.

    Uses state.get_service for session state persistence across reruns.
    Falls back to direct instantiation if state module unavailable.

    Returns:
        PricerService instance
    """
    def _create_pricer_service() -> PricerService:
        janice_key = None
        try:
            janice_key = st.secrets.janice.api_key
        except Exception:
            pass
        return PricerService.create_default(janice_api_key=janice_key)

    try:
        from state import get_service
        from state.market_state import get_active_market_key
        return get_service(f'pricer_service_{get_active_market_key()}', _create_pricer_service)
    except ImportError:
        logger.debug("state module unavailable, creating new PricerService instance")
        return _create_pricer_service()

def get_sde_lookup_service(db: DatabaseConfig, logger_instance: str | None):
    sde = SDELookupService(db,logger_instance=logger_instance)
    return sde
