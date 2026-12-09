"""
Price Service Module

Provides Jita and local market price lookups with a provider chain
(Fuzzwork → Janice) and a process-wide in-memory cache keyed per item
with TTL-based expiry.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Protocol, Optional, Iterable
from enum import Enum, auto
import logging
from math import isfinite
from numbers import Integral
import threading
import time
import requests
import pandas as pd
from sqlalchemy.exc import OperationalError
from config import DatabaseConfig
from logging_config import setup_logging
from sqlalchemy import bindparam, text

logger = setup_logging(__name__, log_file="price_service.log")

# Type alias for clarity
TypeID = int
Price = float

_PRICE_SERVICE_LOCK = threading.Lock()
_PRICE_SERVICES: dict[str, "JitaPriceService"] = {}
_PRICE_CACHE_LOCK = threading.Lock()
_SHARED_JITA_PRICE_CACHE: dict[TypeID, "CachedPriceEntry"] = {}
_PRICER_JITA_PRICE_CACHE: dict[TypeID, "CachedPriceEntry"] = {}

API_BATCH_SIZE = 250
API_CHUNK_DELAY_SECONDS = 2


def _chunked(values: Iterable[TypeID], chunk_size: int) -> list[list[TypeID]]:
    """Split values into fixed-size chunks, preserving order."""
    items = list(values)
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    return [items[i:i + chunk_size] for i in range(0, len(items), chunk_size)]


# =============================================================================
# Domain Models (Dataclasses)
# =============================================================================

class PriceSource(Enum):
    """Enum for price data sources."""
    LOCAL_MARKET = auto()
    JITA_FUZZWORK = auto()
    JITA_JANICE = auto()
    JITA_DATABASE = auto()
    MARKET_AVERAGE = auto()
    FALLBACK_ZERO = auto()
    MIXED = auto()


@dataclass(frozen=True)
class PriceResult:
    """
    Immutable result of a price lookup.

    frozen=True makes this hashable and safe for caching.
    """
    type_id: TypeID
    sell_price: Price
    buy_price: Price
    source: PriceSource
    success: bool = True
    error_message: Optional[str] = None

    @property
    def has_sell_price(self) -> bool:
        """True when a sell price is available."""
        return self.sell_price > 0

    @property
    def has_buy_price(self) -> bool:
        """True when a buy price is available."""
        return self.buy_price > 0

    @classmethod
    def success_result(
        cls,
        type_id: TypeID,
        sell_price: Price,
        source: PriceSource,
        buy_price: Price = 0.0,
    ) -> "PriceResult":
        """Factory for successful price lookups."""
        return cls(
            type_id=type_id,
            sell_price=sell_price,
            buy_price=buy_price,
            source=source,
            success=sell_price > 0,
        )

    @classmethod
    def failure_result(cls, type_id: TypeID, error: str) -> "PriceResult":
        """Factory for failed price lookups."""
        return cls(
            type_id=type_id,
            sell_price=0.0,
            buy_price=0.0,
            source=PriceSource.FALLBACK_ZERO,
            success=False,
            error_message=error
        )


@dataclass
class BatchPriceResult:
    """Result of a batch price lookup."""
    prices: dict[TypeID, PriceResult] = field(default_factory=dict)
    source: PriceSource = PriceSource.JITA_FUZZWORK
    failed_ids: list[TypeID] = field(default_factory=list)
    # Failed ids whose lookup hit a transient error (timeout, HTTP error).
    # Callers must not cache these: the next request should try again.
    retryable_ids: list[TypeID] = field(default_factory=list)

    @property
    def success_count(self) -> int:
        return sum(1 for p in self.prices.values() if p.success)

    def get_price(self, type_id: Optional[TypeID] = None, default: Price = 0.0) -> Price:
        """
        Get the sell price for a type_id, with default fallback.

        Omit type_id when the batch holds a single item.
        """
        if type_id is None:
            if len(self.prices) > 1:
                raise ValueError("get_price() needs a type_id when the batch holds several items")
            result = next(iter(self.prices.values()), None)
        else:
            result = self.prices.get(type_id)
        return result.sell_price if result and result.success else default

    def to_dict(self) -> dict[TypeID, Price]:
        """Convert to simple type_id -> price mapping."""
        return {tid: r.sell_price for tid, r in self.prices.items() if r.has_sell_price}


def _batch_source(prices: dict[TypeID, PriceResult]) -> PriceSource:
    """Source shared by every priced result: MIXED if they differ, FALLBACK_ZERO if none."""
    sources = {r.source for r in prices.values() if r.source != PriceSource.FALLBACK_ZERO}
    if len(sources) == 1:
        return sources.pop()
    return PriceSource.MIXED if sources else PriceSource.FALLBACK_ZERO

@dataclass
class FitCostAnalysis:
    """
    Analysis of a fit's cost compared to Jita prices.

    Encapsulates the logic that was in calculate_jita_fit_cost_and_delta().
    """
    fit_id: int
    local_cost: Price
    jita_cost: Price
    missing_prices: list[TypeID] = field(default_factory=list)

    @property
    def delta_percentage(self) -> Optional[float]:
        """Percentage difference from Jita. None if Jita cost is 0."""
        if self.jita_cost <= 0:
            return None
        return ((self.local_cost - self.jita_cost) / self.jita_cost) * 100


@dataclass(frozen=True)
class CachedPriceEntry:
    """Cached price entry with a per-record timestamp."""
    result: PriceResult
    cached_at: float


# =============================================================================
# Provider Protocol (Strategy Pattern)
# =============================================================================

class PriceProvider(Protocol):
    """
    Protocol defining what a price provider must implement.

    Using Protocol instead of ABC allows structural subtyping -
    any class with these methods works, no inheritance required.
    """

    def get_price(self, type_id: TypeID) -> PriceResult:
        """Get price for a single item."""
        ...

    def get_prices(self, type_ids: list[TypeID]) -> BatchPriceResult:
        """Get prices for multiple items."""
        ...

    @property
    def name(self) -> str:
        """Provider name for logging."""
        ...


# =============================================================================
# Concrete Providers
# =============================================================================

class FuzzworkProvider:
    """
    Price provider using Fuzzwork API.

    Used after the database provider for explicit Pricer submissions. Other
    pages remain database-only to avoid network calls during normal renders.
    """

    BASE_URL = "https://market.fuzzwork.co.uk/aggregates/"
    REGION_JITA = 10000002
    TIMEOUT = 30
    BATCH_SIZE = API_BATCH_SIZE
    CHUNK_DELAY_SECONDS = API_CHUNK_DELAY_SECONDS

    def __init__(self, logger: Optional[logging.Logger] = None, timeout: float = TIMEOUT):
        self._logger = logger or logging.getLogger(__name__)
        self._timeout = timeout

    @property
    def name(self) -> str:
        return "Fuzzwork"

    def get_price(self, type_id: TypeID) -> PriceResult:
        """Get price for a single item from Fuzzwork."""
        result = self.get_prices([type_id])
        return result.prices.get(type_id, PriceResult.failure_result(type_id, "Not found"))

    def get_prices(self, type_ids: list[TypeID]) -> BatchPriceResult:
        """Batch fetch prices from Fuzzwork API."""
        if not type_ids:
            return BatchPriceResult()
        all_prices: dict[TypeID, PriceResult] = {}
        failed_ids: set[TypeID] = set()
        retryable_ids: set[TypeID] = set()
        chunks = _chunked(type_ids, self.BATCH_SIZE)

        for index, chunk in enumerate(chunks):
            try:
                type_ids_str = ','.join(map(str, chunk))
                url = f"{self.BASE_URL}?region={self.REGION_JITA}&types={type_ids_str}"
                self._logger.info(
                    "Price API call Fuzzwork chunk %s/%s for %s item(s)",
                    index + 1,
                    len(chunks),
                    len(chunk),
                )

                response = requests.get(url, timeout=self._timeout)
                response.raise_for_status()

                data = response.json()
                chunk_result = self._parse_response(data, chunk)
                all_prices.update(chunk_result.prices)
                failed_ids.update(chunk_result.failed_ids)

            except requests.exceptions.RequestException as e:
                # One failed request means Fuzzwork is slow or down. Skip the
                # remaining chunks rather than wait out each one's timeout.
                self._logger.error(
                    "Fuzzwork API error on chunk %s/%s, skipping remaining chunks: %s",
                    index + 1, len(chunks), e,
                )
                skipped = [tid for rest in chunks[index:] for tid in rest]
                failed_ids.update(skipped)
                retryable_ids.update(skipped)
                break

            if index < len(chunks) - 1:
                time.sleep(self.CHUNK_DELAY_SECONDS)

        return BatchPriceResult(
            prices=all_prices,
            source=PriceSource.JITA_FUZZWORK,
            failed_ids=sorted(failed_ids),
            retryable_ids=sorted(retryable_ids),
        )

    def _parse_response(self, data: dict, requested_ids: list[TypeID]) -> BatchPriceResult:
        """Parse Fuzzwork JSON response into BatchPriceResult."""
        prices = {}
        failed = []
        if not isinstance(data, dict):
            return BatchPriceResult(
                source=PriceSource.JITA_FUZZWORK, failed_ids=list(requested_ids)
            )

        for type_id in requested_ids:
            try:
                item = data[str(type_id)]
                sell = item.get("sell", {}).get("percentile")
                buy = item.get("buy", {}).get("percentile")
                if sell is None and buy is None:
                    raise ValueError("No buy/sell percentile price")
                sell_price = float(sell or 0.0)
                buy_price = float(buy or 0.0)
                if not all(isfinite(price) and price >= 0 for price in (sell_price, buy_price)):
                    raise ValueError("Invalid buy/sell percentile price")
                result = PriceResult.success_result(
                    type_id=type_id,
                    sell_price=sell_price,
                    buy_price=buy_price,
                    source=PriceSource.JITA_FUZZWORK,
                )
                prices[type_id] = result
                if not result.success:
                    failed.append(type_id)
            except (KeyError, AttributeError, TypeError, ValueError) as error:
                failed.append(type_id)
                self._logger.warning("Invalid Fuzzwork price for type_id %s: %s", type_id, error)

        return BatchPriceResult(
            prices=prices,
            source=PriceSource.JITA_FUZZWORK,
            failed_ids=failed
        )


class JaniceProvider:
    """
    Price provider using Janice API.

    NOT in the default provider chain. Jita prices are served from the
    backend-populated ``jita_prices`` table (see ``DatabasePriceProvider``
    and ``JitaPriceService.create_default``). This class is retained for
    explicit / out-of-band use only.
    """

    BASE_URL = "https://janice.e-351.com/api/rest/v2/pricer"
    MARKET_JITA = 2
    TIMEOUT = 30
    BATCH_SIZE = API_BATCH_SIZE
    CHUNK_DELAY_SECONDS = API_CHUNK_DELAY_SECONDS

    def __init__(self, api_key: str, logger: Optional[logging.Logger] = None):
        self._api_key = api_key
        self._logger = logger or logging.getLogger(__name__)

    @property
    def name(self) -> str:
        return "Janice"

    def get_price(self, type_id: TypeID) -> PriceResult:
        """Get price for a single item from Janice."""
        try:
            url = f"{self.BASE_URL}/{type_id}?market={self.MARKET_JITA}"
            headers = {'X-ApiKey': self._api_key, 'accept': 'application/json'}
            self._logger.info("Price API call: Janice single lookup for type_id %s", type_id)

            response = requests.get(url, headers=headers, timeout=self.TIMEOUT)
            response.raise_for_status()

            data = response.json()
            prices = data.get('top5AveragePrices', {})
            sell_price = prices.get('sellPrice')
            buy_price = prices.get('buyPrice')

            if sell_price is not None or buy_price is not None:
                return PriceResult.success_result(
                    type_id=type_id,
                    sell_price=float(sell_price or 0.0),
                    buy_price=float(buy_price or 0.0),
                    source=PriceSource.JITA_JANICE,
                )
            return PriceResult.failure_result(type_id, "No buy/sell price in response")

        except Exception as e:
            self._logger.error(f"Janice API error for {type_id}: {e}")
            return PriceResult.failure_result(type_id, str(e))

    def get_prices(self, type_ids: list[TypeID]) -> BatchPriceResult:
        """Batch fetch prices from Janice API."""
        if not type_ids:
            return BatchPriceResult()

        prices: dict[TypeID, PriceResult] = {}
        failed_ids: set[TypeID] = set()
        chunks = _chunked(type_ids, self.BATCH_SIZE)

        for index, chunk in enumerate(chunks):
            try:
                body = '\n'.join(map(str, chunk))
                headers = {
                    'X-ApiKey': self._api_key,
                    'accept': 'application/json',
                    'Content-Type': 'text/plain'
                }
                params = {'market': str(self.MARKET_JITA)}
                self._logger.info(
                    "Price API call: Janice chunk %s/%s for %s item(s)",
                    index + 1,
                    len(chunks),
                    len(chunk),
                )

                response = requests.post(
                    self.BASE_URL,
                    data=body,
                    headers=headers,
                    params=params,
                    timeout=self.TIMEOUT
                )
                response.raise_for_status()

                chunk_result = self._parse_response(response.json(), chunk)
                prices.update(chunk_result.prices)
                failed_ids.update(chunk_result.failed_ids)

            except Exception as e:
                self._logger.error("Janice batch API error on chunk %s/%s: %s", index + 1, len(chunks), e)
                failed_ids.update(chunk)

            if index < len(chunks) - 1:
                time.sleep(self.CHUNK_DELAY_SECONDS)

        return BatchPriceResult(
            prices=prices,
            source=PriceSource.JITA_JANICE,
            failed_ids=sorted(failed_ids),
        )

    def _parse_response(self, data, requested_ids: list[TypeID]) -> BatchPriceResult:
        """Parse Janice JSON response.

        The v2 /pricer endpoint returns a JSON array of price entries directly,
        while legacy appraisal endpoints wrap entries under ``appraisalItems``.
        Accept both shapes — and per-entry, accept either v2 (``itemType.eid``
        + top-level ``top5AveragePrices``) or appraisal (``typeID`` + nested
        ``prices.top5AveragePrices``).
        """
        if isinstance(data, list):
            items = data
        elif isinstance(data, dict):
            items = data.get('appraisalItems') or []
        else:
            items = []

        prices: dict[TypeID, PriceResult] = {}
        found_ids: set[TypeID] = set()

        for item in items:
            if not isinstance(item, dict):
                continue

            item_type = item.get('itemType') if isinstance(item.get('itemType'), dict) else None
            raw_type_id = item_type.get('eid') if item_type else None
            if raw_type_id is None:
                raw_type_id = item.get('typeID') or item.get('id')
            try:
                type_id = int(raw_type_id) if raw_type_id is not None else None
            except (TypeError, ValueError):
                type_id = None
            if type_id is None:
                continue

            top5 = item.get('top5AveragePrices')
            if not isinstance(top5, dict):
                nested = item.get('prices') if isinstance(item.get('prices'), dict) else {}
                top5 = nested.get('top5AveragePrices') if isinstance(nested, dict) else {}
                top5 = top5 if isinstance(top5, dict) else {}

            sell_price = top5.get('sellPrice')
            buy_price = top5.get('buyPrice')

            found_ids.add(type_id)
            if sell_price is not None or buy_price is not None:
                prices[type_id] = PriceResult.success_result(
                    type_id=type_id,
                    sell_price=float(sell_price or 0.0),
                    buy_price=float(buy_price or 0.0),
                    source=PriceSource.JITA_JANICE,
                )

        failed = [tid for tid in requested_ids if tid not in prices]

        return BatchPriceResult(
            prices=prices,
            source=PriceSource.JITA_JANICE,
            failed_ids=failed,
        )


class DatabasePriceProvider:
    """Reads Jita prices from the jita_prices table (populated by backend pipeline)."""

    def __init__(self, db_config: DatabaseConfig, logger: Optional[logging.Logger] = None):
        self._db = db_config
        self._logger = logger or logging.getLogger(__name__)

    @property
    def name(self) -> str:
        return "DatabaseJitaCache"

    def get_price(self, type_id: TypeID) -> PriceResult:
        result = self.get_prices([type_id])
        return result.prices.get(type_id, PriceResult.failure_result(type_id, "Not found"))

    def get_prices(self, type_ids: list[TypeID]) -> BatchPriceResult:
        if not type_ids:
            return BatchPriceResult(source=PriceSource.JITA_DATABASE)

        try:
            query = text(
                "SELECT type_id, sell_price, buy_price, last_updated "
                "FROM jita_prices WHERE type_id IN :ids"
            ).bindparams(bindparam("ids", expanding=True))
            with self._db.engine.connect() as conn:
                df = pd.read_sql_query(query, conn, params={"ids": list(type_ids)})
            if not df.empty:
                max_updated = df['last_updated'].max()
                try:
                    updated_dt = datetime.fromisoformat(max_updated).replace(tzinfo=timezone.utc)
                    age_hours = (datetime.now(timezone.utc) - updated_dt).total_seconds() / 3600
                    if age_hours > 4:
                        self._logger.warning(
                            "jita_prices data is %.1f hours old (last_updated: %s)",
                            age_hours, max_updated,
                        )
                except (ValueError, TypeError):
                    self._logger.warning(
                        "Could not parse last_updated value: %r", max_updated,
                    )

            prices = {}

            for _, row in df.iterrows():
                tid = int(row['type_id'])
                try:
                    sell_price = float(row.get('sell_price') or 0)
                    buy_price = float(row.get('buy_price') or 0)
                except (ValueError, TypeError) as e:
                    self._logger.warning(
                        "Non-numeric price for type_id %s: %s", tid, e,
                    )
                    continue

                if sell_price > 0 or buy_price > 0:
                    prices[tid] = PriceResult.success_result(
                        type_id=tid,
                        sell_price=sell_price,
                        buy_price=buy_price,
                        source=PriceSource.JITA_DATABASE,
                    )

            failed = [tid for tid in type_ids if tid not in prices]

            return BatchPriceResult(
                prices=prices,
                source=PriceSource.JITA_DATABASE,
                failed_ids=failed,
            )

        except OperationalError as e:
            if "no such table" in str(e):
                self._logger.debug("jita_prices table not available yet: %s", e)
            else:
                self._logger.error("Database error querying jita_prices: %s", e)
            return BatchPriceResult(failed_ids=list(type_ids), source=PriceSource.JITA_DATABASE)
        except Exception as e:
            self._logger.error("Unexpected error querying jita_prices: %s", e)
            return BatchPriceResult(failed_ids=list(type_ids), source=PriceSource.JITA_DATABASE)


class LocalMarketProvider:
    """
    Price provider using local market database.

    Fetches prices from the local marketstats table.
    """

    def __init__(self, db_config, logger: Optional[logging.Logger] = None):
        self._db = db_config
        self._logger = logger or logging.getLogger(__name__)

    @property
    def name(self) -> str:
        return "LocalMarket"

    def get_price(self, type_id: TypeID) -> PriceResult:
        """Get price from local market data."""
        result = self.get_prices([type_id])
        return result.prices.get(type_id, PriceResult.failure_result(type_id, "Not found"))

    def get_prices(self, type_ids: list[TypeID]) -> BatchPriceResult:
        """Batch fetch from local marketstats table."""
        if not type_ids:
            return BatchPriceResult(source=PriceSource.LOCAL_MARKET)

        try:
            query = text(
                "SELECT type_id, price, avg_price FROM marketstats WHERE type_id IN :ids"
            ).bindparams(bindparam("ids", expanding=True))

            with self._db.engine.connect() as conn:
                df = pd.read_sql_query(query, conn, params={"ids": list(type_ids)})

            return self._parse_dataframe(df, type_ids)

        except Exception as e:
            self._logger.error(f"Local market query error: {e}")
            return BatchPriceResult(failed_ids=type_ids, source=PriceSource.LOCAL_MARKET)

    def _parse_dataframe(self, df: pd.DataFrame, requested_ids: list[TypeID]) -> BatchPriceResult:
        """Parse DataFrame into BatchPriceResult."""
        prices = {}
        found_ids = set()

        for _, row in df.iterrows():
            type_id = int(row['type_id'])
            found_ids.add(type_id)

            # Prefer price, fall back to avg_price
            price = row.get('price') if pd.notna(row.get('price')) else row.get('avg_price')

            if pd.notna(price) and price > 0:
                prices[type_id] = PriceResult.success_result(
                    type_id=type_id,
                    sell_price=float(price),
                    buy_price=0.0,
                    source=PriceSource.LOCAL_MARKET,
                )

        failed = [tid for tid in requested_ids if tid not in prices]

        return BatchPriceResult(
            prices=prices,
            source=PriceSource.LOCAL_MARKET,
            failed_ids=failed
        )


# =============================================================================
# Chain of Responsibility - Fallback Provider
# =============================================================================

class FallbackPriceProvider:
    """
    Price provider that tries multiple providers in order.

    Implements Chain of Responsibility pattern - if one provider fails,
    it automatically tries the next one.
    """

    def __init__(
        self,
        providers: list[PriceProvider],
        logger: Optional[logging.Logger] = None
    ):
        """
        Initialize with ordered list of providers.

        Args:
            providers: List of providers to try, in order of preference
        """
        self._providers = providers
        self._logger = logger or logging.getLogger(__name__)

    @property
    def name(self) -> str:
        names = [p.name for p in self._providers]
        return f"Fallback({' -> '.join(names)})"

    def get_price(self, type_id: TypeID) -> PriceResult:
        """Try each provider until one yields a sell price."""
        result = self.get_prices([type_id])
        return result.prices.get(type_id, PriceResult.failure_result(type_id, "All providers failed"))

    def get_prices(self, type_ids: list[TypeID]) -> BatchPriceResult:
        """
        Try each provider for remaining items.

        More efficient than individual lookups - tracks which IDs
        still need pricing and only queries those.

        Note: if Provider A returns only a buy price (no sell) for a
        type_id, that result is stored but the id stays in remaining_ids.
        A later provider replaces it only with a result that has a sell
        price; another buy-only result does not override the earlier
        provider's buy price.
        """
        all_prices: dict[TypeID, PriceResult] = {}
        remaining_ids = set(type_ids)
        retryable_ids: set[TypeID] = set()

        for provider in self._providers:
            if not remaining_ids:
                break

            try:
                result = provider.get_prices(list(remaining_ids))
                retryable_ids.update(result.retryable_ids)

                for type_id, price_result in result.prices.items():
                    if not price_result.has_sell_price and not price_result.has_buy_price:
                        continue
                    if not price_result.has_sell_price and type_id in all_prices:
                        continue

                    all_prices[type_id] = price_result

                    if price_result.has_sell_price:
                        remaining_ids.discard(type_id)

                self._logger.debug(
                    f"{provider.name}: got {result.success_count} prices, "
                    f"{len(remaining_ids)} remaining"
                )

            except Exception as e:
                self._logger.warning(f"{provider.name} batch failed: {e}")
                retryable_ids.update(remaining_ids)
                continue

        failed_ids = list(remaining_ids)
        for type_id in failed_ids:
            if type_id not in all_prices:
                all_prices[type_id] = PriceResult.failure_result(type_id, "All providers failed")

        return BatchPriceResult(
            prices=all_prices,
            source=_batch_source(all_prices),
            failed_ids=failed_ids,
            retryable_ids=sorted(retryable_ids & remaining_ids),
        )


# =============================================================================
# Main Price Service (Facade)
# =============================================================================

class JitaPriceService:
    """
    Main price service - facade for all price operations.

    This is the primary interface that Streamlit pages should use.
    It hides the complexity of providers, caching, and fallback logic.

    Example usage:
        service = JitaPriceService.create_default()

        # One id or a list of ids
        tritanium_sell = service.get_jita_prices(34).get_price()
        result = service.get_jita_prices([34, 35, 36])

        # Fit cost analysis
        analysis = service.analyze_fit_cost(fit_df, local_cost=1_000_000)
    """

    def __init__(
        self,
        jita_provider: PriceProvider,
        local_provider: Optional[PriceProvider] = None,
        logger: Optional[logging.Logger] = None,
        cache_ttl: int = 3600,
        price_cache: Optional[dict[TypeID, CachedPriceEntry]] = None,
    ):
        """
        Initialize price service with providers.

        Args:
            jita_provider: Provider for Jita prices (usually FallbackProvider)
            local_provider: Provider for local market prices (optional)
            logger: Logger instance
            cache_ttl: Cache time-to-live in seconds
            price_cache: Shared cache store for Jita prices
        """
        self._jita_provider = jita_provider
        self._local_provider = local_provider
        self._logger = logger or logging.getLogger(__name__)
        self._cache_ttl = cache_ttl

        self._price_cache = price_cache if price_cache is not None else {}

    @classmethod
    def create_default(
        cls, db_config=None, janice_api_key: Optional[str] = None,
        *, allow_api_fallback: bool = False, api_timeout: float = FuzzworkProvider.TIMEOUT,
    ) -> "JitaPriceService":
        """
        Factory method to create service with default configuration.

        This is the recommended way to instantiate the service.

        Database prices take priority. Pricer opts into Fuzzwork fallback for
        missing sell prices; ordinary page renders stay database-only.
        ``api_timeout`` is the per-request Fuzzwork timeout in seconds.
        ``janice_api_key`` is retained for compatibility and is unused.
        """
        logger = logging.getLogger(__name__)

        # Only explicit pricing requests opt into live lookups.
        providers = []
        if db_config:
            providers.append(DatabasePriceProvider(db_config, logger))
        if allow_api_fallback:
            providers.append(FuzzworkProvider(logger, timeout=api_timeout))

        jita_provider = FallbackPriceProvider(providers, logger)

        # Optional local provider
        local_provider = None
        if db_config:
            local_provider = LocalMarketProvider(db_config, logger)

        return cls(
            jita_provider=jita_provider,
            local_provider=local_provider,
            logger=logger,
            price_cache=(
                _PRICER_JITA_PRICE_CACHE if allow_api_fallback
                else _SHARED_JITA_PRICE_CACHE
            ),
        )

    # -------------------------------------------------------------------------
    # Public API
    # -------------------------------------------------------------------------

    def get_jita_prices(self, type_ids: TypeID | list[TypeID]) -> BatchPriceResult:
        """Get Jita prices for one type_id or a list of them."""
        # Integral, not int: ids read from pandas arrive as numpy integers.
        if isinstance(type_ids, Integral):
            type_ids = [type_ids]

        # Dedupe first so large multibuy lists do not resend the same type IDs.
        unique_type_ids = list(dict.fromkeys(type_ids))

        # Separate cached and uncached
        cached: dict[TypeID, PriceResult] = {}
        uncached = []

        for type_id in unique_type_ids:
            cached_result = self._get_cached_result(type_id)
            if cached_result is None:
                uncached.append(type_id)
                continue
            cached[type_id] = cached_result

        # Fetch uncached items through the configured provider chain.
        retryable_ids: list[TypeID] = []
        if uncached:
            result = self._jita_provider.get_prices(uncached)
            retryable_ids = result.retryable_ids
            retryable = set(retryable_ids)
            for type_id, price_result in result.prices.items():
                if type_id not in retryable:
                    self._cache_result(type_id, price_result)
            cached.update(result.prices)
        return BatchPriceResult(
            prices=cached,
            source=_batch_source(cached),
            failed_ids=[tid for tid in unique_type_ids if tid not in cached or not cached[tid].success],
            retryable_ids=retryable_ids,
        )

    def analyze_fit_cost(
        self,
        fit_data: pd.DataFrame,
        local_cost: Price,
        jita_price_map: Optional[dict[TypeID, Price]] = None
    ) -> FitCostAnalysis:
        """
        Analyze fit cost compared to Jita prices.

        Replaces calculate_jita_fit_cost_and_delta() from doctrines.py.

        Args:
            fit_data: DataFrame with columns: type_id, fit_qty
            local_cost: Current local market cost of the fit
            jita_price_map: Optional pre-fetched Jita prices

        Returns:
            FitCostAnalysis with cost comparison data
        """
        if fit_data.empty:
            return FitCostAnalysis(fit_id=0, local_cost=local_cost, jita_cost=0.0)

        fit_id = int(fit_data['fit_id'].iloc[0]) if 'fit_id' in fit_data.columns else 0

        # Get Jita prices (use provided map or fetch)
        type_ids = fit_data['type_id'].unique().tolist()
        jita_prices = jita_price_map or self.get_jita_prices(type_ids).to_dict()

        # Calculate Jita cost
        jita_cost = 0.0
        missing = []

        for _, row in fit_data.iterrows():
            type_id = int(row['type_id'])
            fit_qty = int(row['fit_qty'])

            if type_id in jita_prices and jita_prices[type_id] > 0:
                jita_cost += fit_qty * jita_prices[type_id]
            else:
                missing.append(type_id)

        return FitCostAnalysis(
            fit_id=fit_id,
            local_cost=local_cost,
            jita_cost=jita_cost,
            missing_prices=missing
        )

    def fill_null_prices(
        self,
        df: pd.DataFrame,
        price_column: str = 'price',
        type_id_column: str = 'type_id'
    ) -> pd.DataFrame:
        """
        Fill null prices in a DataFrame with Jita prices.

        Replaces the null price handling logic in create_fit_df().

        Args:
            df: DataFrame with price and type_id columns
            price_column: Name of the price column
            type_id_column: Name of the type_id column

        Returns:
            DataFrame with null prices filled
        """
        df = df.copy()

        null_mask = df[price_column].isna()
        if not null_mask.any():
            return df

        null_type_ids = df.loc[null_mask, type_id_column].unique().tolist()
        self._logger.info(f"Filling {len(null_type_ids)} null prices")

        # Try local market first
        if self._local_provider:
            local_result = self._local_provider.get_prices(null_type_ids)
            for type_id, price_result in local_result.prices.items():
                if price_result.success:
                    mask = (df[type_id_column] == type_id) & df[price_column].isna()
                    df.loc[mask, price_column] = price_result.sell_price
                    self._logger.debug(
                        f"Filled {type_id} with local price: {price_result.sell_price}"
                    )

        # Then try Jita for remaining nulls
        still_null = df[price_column].isna()
        if still_null.any():
            remaining_ids = df.loc[still_null, type_id_column].unique().tolist()
            jita_result = self.get_jita_prices(remaining_ids)

            for type_id, price_result in jita_result.prices.items():
                if price_result.success:
                    mask = (df[type_id_column] == type_id) & df[price_column].isna()
                    df.loc[mask, price_column] = price_result.sell_price
                    self._logger.debug(
                        f"Filled {type_id} with Jita price: {price_result.sell_price}"
                    )

        # Final fallback: fill remaining with 0
        remaining_nulls = df[price_column].isna().sum()
        if remaining_nulls > 0:
            self._logger.warning(f"Filling {remaining_nulls} prices with 0")
            df[price_column] = df[price_column].fillna(0)

        return df

    def _cache_result(self, type_id: TypeID, result: PriceResult) -> None:
        """Store a price result with its cache timestamp.

        Note: failure results are cached too (negative caching), for the same
        ``cache_ttl``. So after the backend repopulates an empty/stale
        ``jita_prices`` table, an in-memory "unavailable" entry can persist for
        up to ``cache_ttl`` seconds before it is re-fetched. This is accepted:
        it bounds request pressure, and a stale unavailable is shown as a blank
        ("—"), never a misleading 0. Lower ``cache_ttl`` if faster recovery is
        needed.
        """
        with _PRICE_CACHE_LOCK:
            self._price_cache[type_id] = CachedPriceEntry(
                result=result,
                cached_at=time.monotonic(),
            )

    def _get_cached_result(self, type_id: TypeID) -> Optional[PriceResult]:
        """Return a cached result if it has not expired."""
        with _PRICE_CACHE_LOCK:
            cached_entry = self._price_cache.get(type_id)
            if cached_entry is None:
                return None
            if self._is_cache_entry_expired(cached_entry):
                self._price_cache.pop(type_id, None)
                return None
            return cached_entry.result

    def _is_cache_entry_expired(self, cached_entry: CachedPriceEntry) -> bool:
        """Check whether a cached entry is older than the configured TTL."""
        return (time.monotonic() - cached_entry.cached_at) >= self._cache_ttl

    # NOTE: Per-entry TTL is intentional here.  Streamlit's @st.cache_data
    # caches entire function results keyed by arguments, so each unique
    # type_id combination becomes a separate cache entry with no
    # deduplication across overlapping batches.  The per-item dict gives
    # item-level granularity: a type_id fetched in one batch is immediately
    # available to all subsequent calls regardless of batch composition.


# =============================================================================
# Streamlit Integration
# =============================================================================

def get_price_service(
    db_alias: Optional[str] = None,
    janice_api_key: Optional[str] = None,
    market_key: Optional[str] = None,
    *, allow_api_fallback: bool = False,
    api_timeout: float = FuzzworkProvider.TIMEOUT,
) -> JitaPriceService:
    """
    Get or create a JitaPriceService instance.

    Reuses one process-wide service instance per market key so the
    in-memory price cache survives across Streamlit sessions.

    Example:
        from services.price_service import get_price_service

        service = get_price_service()
        prices = service.get_jita_prices([34, 35, 36])
    """
    from settings_service import resolve_db_alias
    resolved_db_alias = resolve_db_alias(db_alias)
    resolved_market_key = market_key

    if resolved_market_key is None:
        try:
            from state.market_state import get_active_market_key
            resolved_market_key = get_active_market_key()
        except (ImportError, Exception):
            resolved_market_key = resolved_db_alias

    service_key = f"price_service_{resolved_market_key}_{allow_api_fallback}"

    def _create_price_service() -> JitaPriceService:
        janice_key = janice_api_key
        if janice_key is None:
            try:
                import streamlit as st
                janice_key = st.secrets.janice.api_key
            except Exception:
                janice_key = None

        db_config = DatabaseConfig(resolved_db_alias)
        return JitaPriceService.create_default(
            db_config=db_config,
            janice_api_key=janice_key,
            allow_api_fallback=allow_api_fallback,
            api_timeout=api_timeout,
        )

    with _PRICE_SERVICE_LOCK:
        service = _PRICE_SERVICES.get(service_key)
        if service is None:
            service = _create_price_service()
            _PRICE_SERVICES[service_key] = service
        return service


