"""
Doctrine Repository

Encapsulates all database access for doctrine-related data.
Consolidates queries scattered across:
- doctrines.py (get_all_fit_data, get_target_from_fit_id, new_get_targets)
- doctrine_status.py (get_fit_name, get_ship_target, get_module_stock_list)
- doctrine_report.py (get_fit_name_from_db, get_doctrine_lead_ship, get_module_stock_list)

Design Principles:
1. Single Responsibility - Only database access, no business logic
2. Dependency Injection - Receives DatabaseConfig, doesn't create it
3. Consistent return types - Returns DataFrames or Optional values
4. Error handling - Logs errors and provides sensible defaults
"""

from typing import Optional
import logging
import pandas as pd
from sqlalchemy import text, bindparam

from config import DatabaseConfig, DEFAULT_SHIP_TARGET
from domain import FitItem, ModuleStock, Doctrine, ShipStock
import streamlit as st
from logging_config import setup_logging
from repositories.base import BaseRepository
from settings_service import get_doctrine_override
logger = setup_logging(__name__, log_file="doctrine_repo.log")

DOCTRINE_FITS_COLUMNS = [
    "id",
    "doctrine_name",
    "fit_name",
    "ship_type_id",
    "doctrine_id",
    "fit_id",
    "ship_name",
    "target",
    "market_flag",
    "friendly_name",
]


FIT_DOCTRINE_COLUMNS = ["fit_id", "doctrine_id", "doctrine_name", "friendly_name"]


def _empty_doctrine_fits_df() -> pd.DataFrame:
    return pd.DataFrame(columns=DOCTRINE_FITS_COLUMNS)


class DoctrineRepository:
    """
    Repository for all doctrine-related database operations.

    Centralizes database queries that were previously scattered across
    multiple files, eliminating duplication and providing a single
    source of truth for data access patterns.

    ## Attributes:
    - `db`: DatabaseConfig instance for the market database
    - `logger`: Optional logger instance

    ## All Methods:
    - `get_all_fits()`: Get all fit data from the doctrines table
    - `get_fit_by_id(fit_id)`: Get all items for a specific fit
    - `get_fits_by_type_id(type_id)`: Get all fits containing a specific type
    - `get_all_targets()`: Get all ship targets
    - `get_target_quantities()`: Get the active market's total doctrine demand (MAX fit_qty*ship_target) per type_id
    - `get_fit_doctrines()`: Get every (fit_id, doctrine) pairing, not market-scoped
    - `get_target_by_fit_id(fit_id)`: Get target stock level for a specific fit
    - `get_target_by_ship_id(ship_id)`: Get target stock level for a specific ship type
    - `get_fit_name(fit_id)`: Get the display name for a fit
    - `get_all_doctrine_compositions()`: Get all doctrine compositions
    - `get_doctrine_fit_ids(doctrine_name)`: Get all fit IDs belonging to a specific doctrine
    - `get_doctrine_lead_ship(doctrine_id)`: Get the lead ship type ID for a doctrine
    - `get_module_stock_info(type_id)`: Get stock information for a specific module
    - `get_module_usage(type_id)`: Get usage information for a module
    - `get_module_stock(type_id)`: Get complete module stock information as a domain model
    - `get_multiple_module_stocks(type_ids)`: Get stock information for multiple modules
    - `get_ship_stock(type_id)`: Get stock information for a specific ship hull
    - `get_multiple_ship_stocks(type_ids)`: Get stock information for multiple ships
    - `get_avg_prices(type_ids)`: Get average prices for multiple type IDs from marketstats
    - `get_fit_items(fit_id)`: Get all items for a fit as domain models
    - `get_doctrine(doctrine_name)`: Get a complete Doctrine domain model

    ## Example usage:
    ```python
        db = DatabaseConfig("wcmkt")
        repo = DoctrineRepository(db)

        # Get all fit data
        fits_df = repo.get_all_fits()

        # Get target for a specific fit
        target = repo.get_target_by_fit_id(123)

        # Get module stock info
        module = repo.get_module_stock(2048)  # Damage Control II
    """

    def __init__(self, db: DatabaseConfig, logger: Optional[logging.Logger] = None):
        """
        Initialize repository with database configuration.

        Args:
            db: DatabaseConfig instance for the market database
            logger: Optional logger instance
        """
        self._db = db
        self._logger = logger or logging.getLogger(__name__)
        self._reader = BaseRepository(db, self._logger)

    @property
    def db_alias(self) -> str:
        """Alias of the market database this repository reads."""
        return self._db.alias

    # =========================================================================
    # Core Fit Data
    # =========================================================================
    # Moved to outer scope to facilitate caching

    def get_all_fits(self) -> pd.DataFrame:
        try:
            from state.market_state import get_active_market_key
            market_key = get_active_market_key()
        except ImportError:
            logger.debug("state.market_state unavailable, defaulting to 'primary'")
            market_key = "primary"
        except Exception:
            logger.error("Failed to resolve active market key — returning empty DataFrame", exc_info=True)
            return pd.DataFrame()
        return get_all_fits_with_cache(self._db.alias, market_key)

    def get_fit_by_id(self, fit_id: int) -> pd.DataFrame:
        return get_fit_by_id_with_cache(fit_id, self._db.alias)

    def get_all_targets(self) -> pd.DataFrame:
        return get_all_targets_with_cache(self._db.alias)

    def get_target_quantities_or_none(self) -> Optional[pd.DataFrame]:
        """Target quantities for the active market, or None when the lookup failed.

        Use this when a failed lookup must not look like a market with no targets.
        """
        try:
            from state.market_state import get_active_market_key
            market_key = get_active_market_key()
        except ImportError:
            logger.debug("state.market_state unavailable, defaulting to 'primary'")
            market_key = "primary"
        except Exception:
            logger.error(
                "Failed to resolve active market key — no target quantities", exc_info=True
            )
            return None
        try:
            return get_target_quantities_with_cache(self._db.alias, market_key)
        except Exception as e:
            logger.error(f"Failed to get doctrine target quantities: {e}")
            return None

    def get_target_quantities(self) -> pd.DataFrame:
        """Target quantities for the active market; empty when the lookup failed."""
        df = self.get_target_quantities_or_none()
        if df is None:
            return pd.DataFrame(columns=["type_id", "target_qty"])
        return df

    def get_fit_doctrines(self) -> pd.DataFrame:
        """Every (fit_id, doctrine) pairing in doctrine_fits; empty when the read failed.

        Not market-scoped: join on fit_ids from get_all_fits() to scope it.
        """
        try:
            return get_fit_doctrines_with_cache(self._db.alias)
        except Exception as e:
            logger.error(f"Failed to get fit doctrines: {e}")
            return pd.DataFrame(columns=FIT_DOCTRINE_COLUMNS)

    def get_target_by_fit_id(self, fit_id: int, default: int = DEFAULT_SHIP_TARGET) -> int:
        return get_target_by_fit_id_with_cache(fit_id, default, self._db.alias)

    def get_target_by_ship_id(self, ship_id: int, default: int = DEFAULT_SHIP_TARGET) -> int:
        return get_target_by_ship_id_with_cache(ship_id, default, self._db.alias)
    # =========================================================================
    # Fit Names
    # =========================================================================

    def get_fit_name(self, fit_id: int, default: str = "Unknown Fit") -> str:
        return get_fit_name_with_cache(fit_id, default, self._db.alias)

    # =========================================================================
    # Doctrine Compositions
    # =========================================================================

    def get_all_doctrine_compositions(self) -> pd.DataFrame:
        """
        Get doctrine compositions filtered by the active market's key.

        Only returns fits whose market_flag matches the active market
        (e.g. 'primary') or 'both'.

        Returns:
            DataFrame with columns: doctrine_id, doctrine_name, fit_id, market_flag, ...
        """
        query = "SELECT * FROM doctrine_fits"

        try:
            df = self._reader.read_df(query)

            # Filter by active market key
            try:
                from state.market_state import get_active_market_key
                market_key = get_active_market_key()
            except ImportError:
                logger.debug("state.market_state unavailable, defaulting to 'primary'")
                market_key = "primary"
            except Exception:
                logger.error("Failed to resolve active market key — returning empty DataFrame", exc_info=True)
                return _empty_doctrine_fits_df()

            if "market_flag" in df.columns:
                df = df[df["market_flag"].isin([market_key, "both"])]

            return df
        except Exception as e:
            self._logger.error(f"Failed to get doctrine compositions: {e}")
            return _empty_doctrine_fits_df()

    def get_doctrine_fit_ids(self, doctrine_name: str) -> list[int]:
        """
        Get all fit IDs belonging to a specific doctrine.

        Args:
            doctrine_name: Name of the doctrine

        Returns:
            List of fit IDs in this doctrine
        """
        df = self.get_all_doctrine_compositions()
        if df.empty:
            return []

        filtered = df[df['doctrine_name'] == doctrine_name]
        return filtered['fit_id'].unique().tolist()

    def get_doctrine_lead_ship(self, doctrine_id: int) -> Optional[int]:
        """
        Get the lead ship type ID for a doctrine.

        Replaces: doctrine_report.py:get_doctrine_lead_ship()

        Args:
            doctrine_id: The doctrine ID

        Returns:
            Lead ship type ID, or None if not found
        """
        query = text("SELECT lead_ship FROM lead_ships WHERE doctrine_id = :doctrine_id")

        try:
            df = self._reader.read_df(query, params={"doctrine_id": doctrine_id})

            if not df.empty and pd.notna(df.loc[0, 'lead_ship']):
                return int(df.loc[0, 'lead_ship'])
            return None

        except Exception as e:
            self._logger.error(f"Failed to get lead ship for doctrine {doctrine_id}: {e}")
            return None

    # =========================================================================
    # Module Stock
    # =========================================================================

    def get_module_stock_info(self, type_id: int) -> pd.DataFrame:
        """
        Get stock information for a specific module by type_id.

        Args:
            type_id: EVE type ID of the module

        Returns:
            DataFrame with type_name, type_id, total_stock, fits_on_mkt
        """
        query = text("""
            SELECT type_name, type_id, total_stock, fits_on_mkt
            FROM doctrines
            WHERE type_id = :type_id
            LIMIT 1
        """)

        try:
            with self._db.engine.connect() as conn:
                return pd.read_sql_query(query, conn, params={"type_id": type_id})
        except Exception as e:
            self._logger.error(f"Failed to get module stock for type_id={type_id}: {e}")
            return pd.DataFrame()

    def get_module_usage(self, type_id: int) -> pd.DataFrame:
        """
        Get usage information for a module (which fits use it).

        Args:
            type_id: EVE type ID of the module

        Returns:
            DataFrame with ship_name, ship_target, fit_qty
        """
        query = text("""
            SELECT st.ship_name, st.ship_target, d.fit_qty
            FROM doctrines d
            JOIN ship_targets st ON d.fit_id = st.fit_id
            WHERE d.type_id = :type_id
        """)

        try:
            with self._db.engine.connect() as conn:
                return pd.read_sql_query(query, conn, params={"type_id": type_id})
        except Exception as e:
            self._logger.error(f"Failed to get module usage for type_id={type_id}: {e}")
            return pd.DataFrame()

    def get_module_fit_info(self, type_id: int) -> pd.DataFrame:
        """
        Get all doctrine rows that include a module.

        Args:
            type_id: EVE type ID of the module

        Returns:
            DataFrame with fit_id, ship_name, fit_qty, type_name, type_id,
            total_stock, fits_on_mkt — one row per fit using the module.
            Empty DataFrame if the type_id is not in any fit or on query failure.
            Callers must distinguish "not in any fit" from "DB error" via logs.
        """
        query = text("""
            SELECT fit_id, ship_name, fit_qty, type_name, type_id, total_stock, fits_on_mkt
            FROM doctrines
            WHERE type_id = :type_id
        """)
        try:
            with self._db.engine.connect() as conn:
                return pd.read_sql_query(query, conn, params={"type_id": type_id})
        except Exception as e:
            self._logger.error(f"Failed to get module fit info for type_id={type_id}: {e}")
            return pd.DataFrame()

    def get_module_stock(self, type_id: int) -> Optional[ModuleStock]:
        """
        Get complete module stock information as a domain model.

        Combines stock and usage queries into a single ModuleStock object.

        Args:
            type_id: EVE type ID of the module

        Returns:
            ModuleStock instance, or None if not found
        """
        stock_df = self.get_module_stock_info(type_id)
        if stock_df.empty:
            return None

        usage_df = self.get_module_usage(type_id)

        return ModuleStock.from_query_results(stock_df.iloc[0], usage_df)

    def get_multiple_module_stocks(self, type_ids: list[int]) -> dict[int, ModuleStock]:
        """
        Get stock information for multiple modules.

        Args:
            type_ids: List of EVE type IDs

        Returns:
            Dict mapping type_id to ModuleStock
        """
        result = {}
        for tid in type_ids:
            stock = self.get_module_stock(tid)
            if stock:
                result[tid] = stock
        return result

    # =========================================================================
    # Ship Stock
    # =========================================================================

    def get_ship_stock(self, type_id: int) -> Optional[ShipStock]:
        """
        Get stock information for a specific ship hull by type_id.

        Handles ships with multiple fits by using preferred_fits configuration
        from settings.toml. Falls back to first available fit if not configured.

        Args:
            type_id: EVE type ID of the ship

        Returns:
            ShipStock domain model, or None if not found
        """
        preferred_fits = _load_preferred_fits()
        preferred_fit_id = preferred_fits.get(type_id)

        # Build query with optional fit_id filter
        if preferred_fit_id:
            query = text("""
                SELECT type_name, type_id, total_stock, fits_on_mkt, fit_id
                FROM doctrines
                WHERE type_id = :type_id AND fit_id = :fit_id
                LIMIT 1
            """)
            params = {"type_id": type_id, "fit_id": preferred_fit_id}
        else:
            query = text("""
                SELECT type_name, type_id, total_stock, fits_on_mkt, fit_id
                FROM doctrines
                WHERE type_id = :type_id
                LIMIT 1
            """)
            params = {"type_id": type_id}

        try:
            with self._db.engine.connect() as conn:
                df = pd.read_sql_query(query, conn, params=params)

            if df.empty:
                self._logger.warning(f"No stock data found for type_id={type_id}")
                return None

            row = df.iloc[0]

            # Validate required fields
            if pd.isna(row.get('total_stock')) or pd.isna(row.get('type_id')):
                self._logger.warning(f"Invalid stock data for type_id={type_id}")
                return None

            # Get target from ship_id
            ship_target = self.get_target_by_ship_id(type_id)

            return ShipStock.from_query_result(row, ship_target=ship_target)

        except Exception as e:
            self._logger.error(f"Failed to get ship stock for type_id={type_id}: {e}")
            return None

    def get_multiple_ship_stocks(self, type_ids: list[int]) -> dict[int, ShipStock]:
        """
        Get stock information for multiple ships.

        Args:
            type_ids: List of EVE type IDs

        Returns:
            Dict mapping type_id to ShipStock
        """
        result = {}
        for tid in type_ids:
            stock = self.get_ship_stock(tid)
            if stock:
                result[tid] = stock
        return result

    # =========================================================================
    # Market Stats (for price fallback)
    # =========================================================================

    def get_avg_prices(self, type_ids: list[int]) -> dict[int, float]:
        """
        Get average prices for multiple type IDs from marketstats.

        Replaces: doctrines.py avg_price query in create_fit_df()

        Args:
            type_ids: List of type IDs

        Returns:
            Dict mapping type_id to avg_price
        """
        if not type_ids:
            return {}

        placeholders = ','.join(['?' for _ in type_ids])
        query = f"SELECT type_id, avg_price FROM marketstats WHERE type_id IN ({placeholders})"

        try:
            with self._db.engine.connect() as conn:
                df = pd.read_sql_query(query, conn, params=tuple(type_ids))

            return dict(zip(df['type_id'], df['avg_price']))

        except Exception as e:
            self._logger.error(f"Failed to get avg prices: {e}")
            return {}

    # =========================================================================
    # Domain Model Builders
    # =========================================================================

    def get_fit_items(self, fit_id: int) -> list[FitItem]:
        """
        Get all items for a fit as domain models.

        Args:
            fit_id: The fit ID

        Returns:
            List of FitItem instances
        """
        df = self.get_fit_by_id(fit_id)
        if df.empty:
            return []

        return [FitItem.from_dataframe_row(row) for _, row in df.iterrows()]

    def get_doctrine(self, doctrine_name: str) -> Optional[Doctrine]:
        """
        Get a complete Doctrine domain model.

        Args:
            doctrine_name: Name of the doctrine

        Returns:
            Doctrine instance, or None if not found
        """
        compositions_df = self.get_all_doctrine_compositions()
        if compositions_df.empty:
            return None

        doctrine_rows = compositions_df[compositions_df['doctrine_name'] == doctrine_name]
        if doctrine_rows.empty:
            return None

        first_row = doctrine_rows.iloc[0]
        doctrine_id = int(first_row['doctrine_id'])
        fit_ids = doctrine_rows['fit_id'].unique().tolist()
        lead_ship_id = self.get_doctrine_lead_ship(doctrine_id)

        return Doctrine.from_dataframe(
            first_row,
            fit_ids=fit_ids,
            lead_ship_id=lead_ship_id
        )

# =============================================================================
# Configuration Loaders
# =============================================================================

@st.cache_data(ttl=3600)
def _load_preferred_fits() -> dict[int, int]:
    """
    Load preferred fit mappings from settings.toml.

    Maps ship type_id to their preferred fit_id for ships with multiple fits.
    TOML keys are type_id strings (TOML requires string keys); parsed to ints here.
    Cached for 1 hour.

    Returns:
        Dict mapping type_id -> fit_id
    """
    import tomllib
    from pathlib import Path

    try:
        settings_path = Path("settings.toml")
        if not settings_path.exists():
            logger.warning("settings.toml not found, no preferred fits configured")
            return {}

        with open(settings_path, "rb") as f:
            settings = tomllib.load(f)

        raw = settings.get("preferred_fits", {})
        return {int(k): int(v) for k, v in raw.items()}

    except Exception as e:
        logger.error(f"Failed to load preferred fits from settings.toml: {e}")
        return {}

# =============================================================================
# Streamlit Integration
# =============================================================================

def get_doctrine_repository() -> DoctrineRepository:
    """
    Get or create a DoctrineRepository instance for the active market.

    Uses state.get_service for session state persistence across reruns.
    Falls back to direct instantiation if state module unavailable.
    """
    logger.debug("Getting DoctrineRepository")

    def _create_doctrine_repository() -> DoctrineRepository:
        logger.debug("Creating DoctrineRepository instance")
        from state.market_state import get_active_market
        db = DatabaseConfig(get_active_market().database_alias)
        return DoctrineRepository(db)

    try:
        from state import get_service
        from state.market_state import get_active_market_key
        return get_service(f'doctrine_repository_{get_active_market_key()}', _create_doctrine_repository)
    except ImportError:
        logger.debug("state module unavailable, creating new DoctrineRepository instance")
        return _create_doctrine_repository()


# =============================================================================
# Caching Functions
# =============================================================================
# Background refresh is safe here for the same reason as in market_repo: TTL
# expiry never brings new data, and refresh_market_caches() clears every cache
# below after a sync changes the replica.
@st.cache_data(ttl=600, show_spinner="Getting all fits...", refresh_mode="background")
def get_all_fits_with_cache(db_alias: str = "wcmkt", market_key: str = "primary") -> pd.DataFrame:
    """Get fit data from the doctrines table, filtered by market_flag.

    Returns rows whose fit_id appears in doctrine_fits with a market_flag matching
    ``market_key``, the literal ``"both"``, or — when ``[doctrine_override]`` in
    settings.toml targets ``db_alias`` — the override's ``use_market_key`` value.
    """
    logger.info("Getting all fits for market_key=%s ...with cache", market_key)
    db = DatabaseConfig(db_alias)
    reader = BaseRepository(db, logger)
    try:
        fits_df = reader.read_df("SELECT fit_id, market_flag FROM doctrine_fits")
        if "market_flag" in fits_df.columns:
            allowed_flags = [market_key, "both"]
            override_key = get_doctrine_override(db_alias)
            if override_key:
                allowed_flags.append(override_key)
                logger.info(
                    "doctrine_override active: db_alias=%s including market_flag=%s",
                    db_alias, override_key,
                )

            valid_fit_ids = fits_df[
                fits_df["market_flag"].isin(allowed_flags)
            ]["fit_id"].unique()
        else:
            valid_fit_ids = fits_df["fit_id"].unique()

        df = reader.read_df("SELECT * FROM doctrines")
        if "id" in df.columns:
            df = df.set_index("id")

        # Filter to only fits belonging to this market
        df = df[df["fit_id"].isin(valid_fit_ids)]
        if df.empty:
            logger.warning("No valid fit_ids found for market_key=%s", market_key)

        return df
    except Exception as e:
        logger.error(f"Failed to get all fits: {e}")
        return pd.DataFrame()

@st.cache_data(ttl=600, show_spinner="Getting fit {fit_id}...", refresh_mode="background")
def get_fit_by_id_with_cache(fit_id: int, db_alias: str = "wcmkt") -> pd.DataFrame:
    """Get all items for a specific fit."""
    logger.debug(f"Getting fit {fit_id}...with cache")
    query = text("SELECT * FROM doctrines WHERE fit_id = :fit_id")
    reader = BaseRepository(DatabaseConfig(db_alias), logger)
    try:
        return reader.read_df(query, params={"fit_id": fit_id})
    except Exception as e:
        logger.error(f"Failed to get fit {fit_id}: {e}")
        return pd.DataFrame()

@st.cache_data(ttl=600, show_spinner="Getting all ship targets...", refresh_mode="background")
def get_all_targets_with_cache(db_alias: str = "wcmkt") -> pd.DataFrame:
    """Get all ship targets."""
    logger.debug("Getting all ship targets...")
    query = text("SELECT * FROM ship_targets")
    reader = BaseRepository(DatabaseConfig(db_alias), logger)
    try:
        return reader.read_df(query)
    except Exception as e:
        logger.error(f"Failed to get all targets: {e}")
        return pd.DataFrame()

@st.cache_data(
    ttl=600, show_spinner="Getting doctrine target quantities...",
    refresh_mode="background",
)
def get_target_quantities_with_cache(db_alias: str = "wcmkt", market_key: str = "primary") -> pd.DataFrame:
    """Total doctrine demand per type_id: MAX(fit_qty * ship_target) across the
    active market's fits that use each type. Joins doctrines to ship_targets on
    fit_id.

    Mirrors get_all_fits_with_cache market scoping: only fits whose
    doctrine_fits.market_flag matches ``market_key``, the literal ``"both"``, or —
    when ``[doctrine_override]`` in settings.toml targets ``db_alias`` — the
    override's ``use_market_key`` contribute. Without this filter, fits flagged for
    another hub would inflate target_qty and surface as doctrine items.

    Returns a DataFrame with columns: type_id, target_qty. Raises when a read
    fails, so the failure is not cached and callers can tell it from a market
    with no targets (see DoctrineRepository.get_target_quantities_or_none).
    """
    logger.debug("Getting doctrine target quantities for market_key=%s...", market_key)
    reader = BaseRepository(DatabaseConfig(db_alias), logger)
    fits_df = reader.read_df("SELECT fit_id, market_flag FROM doctrine_fits")
    if "market_flag" in fits_df.columns:
        allowed_flags = [market_key, "both"]
        override_key = get_doctrine_override(db_alias)
        if override_key:
            allowed_flags.append(override_key)
        valid_fit_ids = fits_df[
            fits_df["market_flag"].isin(allowed_flags)
        ]["fit_id"].unique().tolist()
    else:
        valid_fit_ids = fits_df["fit_id"].unique().tolist()

    if not valid_fit_ids:
        logger.warning(
            "No valid doctrine fit_ids for market_key=%s — no target quantities", market_key
        )
        return pd.DataFrame(columns=["type_id", "target_qty"])

    query = text(
        """
        SELECT d.type_id, MAX(d.fit_qty * t.ship_target) AS target_qty
        FROM doctrines d
        JOIN ship_targets t ON d.fit_id = t.fit_id
        WHERE d.fit_id IN :fit_ids
        GROUP BY d.type_id
        """
    ).bindparams(bindparam("fit_ids", expanding=True))
    return reader.read_df(query, params={"fit_ids": valid_fit_ids})

@st.cache_data(ttl=600, refresh_mode="background")
def get_fit_doctrines_with_cache(db_alias: str = "wcmkt") -> pd.DataFrame:
    """Every (fit_id, doctrine) pairing in doctrine_fits.

    A fit can belong to several doctrines, so fit_id repeats. Rows are not
    filtered by market_flag: callers join on fit_ids that get_all_fits_with_cache
    already scoped to the hub, which keeps one definition of that scope.

    Raises when the read fails, so the failure is not cached.
    """
    reader = BaseRepository(DatabaseConfig(db_alias), logger)
    query = text(
        """
        SELECT DISTINCT fit_id, doctrine_id, doctrine_name, friendly_name
        FROM doctrine_fits
        WHERE fit_id IS NOT NULL AND doctrine_id IS NOT NULL
        """
    )
    return reader.read_df(query)


@st.cache_data(
    ttl=600, show_spinner="Getting target for fit {fit_id}...",
    refresh_mode="background",
)
def get_target_by_fit_id_with_cache(fit_id: int, default: int = DEFAULT_SHIP_TARGET, db_alias: str = "wcmkt") -> int:
    """Get target stock level for a specific fit."""
    logger.debug(f"Getting target for fit {fit_id}...")
    query = text("SELECT ship_target FROM ship_targets WHERE fit_id = :fit_id")
    reader = BaseRepository(DatabaseConfig(db_alias), logger)
    try:
        df = reader.read_df(query, params={"fit_id": fit_id})
        if not df.empty:
            return int(df.iloc[0]['ship_target'])
        return default
    except Exception as e:
        logger.error(f"Failed to get target for fit {fit_id}: {e}")
        return default

@st.cache_data(
    ttl=600, show_spinner="Getting target for ship {ship_id}...",
    refresh_mode="background",
)
def get_target_by_ship_id_with_cache(ship_id: int, default: int = DEFAULT_SHIP_TARGET, db_alias: str = "wcmkt") -> int:
    """Get target stock level for a specific ship type."""
    logger.debug(f"Getting target for ship {ship_id}...")
    query = text("SELECT ship_target FROM ship_targets WHERE ship_id = :ship_id")
    reader = BaseRepository(DatabaseConfig(db_alias), logger)
    try:
        df = reader.read_df(query, params={"ship_id": ship_id})
        if not df.empty:
            return int(df.iloc[0]['ship_target'])
        return default
    except Exception as e:
        logger.error(f"Failed to get target for ship {ship_id}: {e}")
        return default

def _resolve_doctrine_display_alias(db_alias: str | None = None) -> str | None:
    if db_alias and db_alias != "wcmkt":
        return db_alias
    try:
        from state.market_state import get_active_market

        return get_active_market().database_alias
    except Exception as exc:
        logger.error("Failed to resolve active market for doctrine display names: %s", exc)
        return None


@st.cache_data(ttl=600, refresh_mode="background")
def get_friendly_names_with_cache(db_alias: str = "wcmktnewkeep") -> dict[str, str]:
    """Load doctrine_name -> friendly_name mapping from the doctrine_fits table.

    Returns a dict of {doctrine_name: friendly_name} for all rows where
    friendly_name is not NULL. Cached for 10 minutes.
    """
    query = (
        "SELECT DISTINCT doctrine_name, friendly_name "
        "FROM doctrine_fits "
        "WHERE friendly_name IS NOT NULL"
    )
    db = DatabaseConfig(db_alias)
    reader = BaseRepository(db, logger)
    try:
        df = reader.read_df(text(query))
        return dict(zip(df["doctrine_name"], df["friendly_name"]))
    except Exception as e:
        logger.warning(f"Failed to load friendly names from DB: {e}")
        return {}


def get_doctrine_display_name(raw_name: str, db_alias: str | None = None) -> str:
    """Return the user-friendly display name for a doctrine, or raw_name if unknown."""
    resolved_alias = _resolve_doctrine_display_alias(db_alias)
    if resolved_alias is None:
        return raw_name
    return get_friendly_names_with_cache(resolved_alias).get(raw_name, raw_name)


@st.cache_data(ttl=600, show_spinner="Getting fit name for {fit_id}...", refresh_mode="background")
def get_fit_name_with_cache(fit_id: int, default: str = "Unknown Fit", db_alias: str = "wcmkt") -> str:
    """Get the display name for a fit.

    Checks ship_targets first, then falls back to doctrine_fits.
    """
    logger.debug(f"Getting fit name for {fit_id}...")
    engine = DatabaseConfig(db_alias).engine
    try:
        with engine.connect() as conn:
            # Try ship_targets first
            query = text("SELECT fit_name FROM ship_targets WHERE fit_id = :fit_id")
            df = pd.read_sql_query(query, conn, params={"fit_id": fit_id})
            if not df.empty:
                name = df.iloc[0]['fit_name']
                if pd.notna(name) and str(name).strip():
                    return str(name).strip()

            # Fall back to doctrine_fits
            query = text("SELECT fit_name FROM doctrine_fits WHERE fit_id = :fit_id LIMIT 1")
            df = pd.read_sql_query(query, conn, params={"fit_id": fit_id})
            if not df.empty:
                name = df.iloc[0]['fit_name']
                if pd.notna(name) and str(name).strip():
                    return str(name).strip()

            return default
    except Exception as e:
        logger.error(f"Failed to get fit name for {fit_id}: {e}")
        return default
