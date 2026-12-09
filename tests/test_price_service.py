"""Tests for JitaPriceService caching behavior."""

from types import SimpleNamespace
from unittest.mock import Mock, call, patch


class DummyPriceProvider:
    """Simple provider that tracks how many fetches were performed."""

    def __init__(self):
        self.calls = 0

    @property
    def name(self) -> str:
        return "Dummy"

    def get_price(self, type_id: int):
        from services.price_service import PriceResult, PriceSource

        self.calls += 1
        return PriceResult.success_result(type_id, float(self.calls), PriceSource.JITA_FUZZWORK)

    def get_prices(self, type_ids: list[int]):
        from services.price_service import BatchPriceResult

        return BatchPriceResult(prices={type_id: self.get_price(type_id) for type_id in type_ids})


class StaticPriceProvider:
    """Provider that returns predefined price results."""

    def __init__(self, name: str, prices: dict[int, tuple[float, float]]):
        self._name = name
        self._prices = prices

    @property
    def name(self) -> str:
        return self._name

    def get_price(self, type_id: int):
        from services.price_service import BatchPriceResult, PriceResult

        return self.get_prices([type_id]).prices.get(
            type_id,
            PriceResult.failure_result(type_id, "Not found"),
        )

    def get_prices(self, type_ids: list[int]):
        from services.price_service import BatchPriceResult, PriceResult, PriceSource

        prices = {}
        failed_ids = []
        for type_id in type_ids:
            if type_id not in self._prices:
                failed_ids.append(type_id)
                continue
            sell_price, buy_price = self._prices[type_id]
            prices[type_id] = PriceResult(
                type_id=type_id,
                sell_price=sell_price,
                buy_price=buy_price,
                source=PriceSource.JITA_FUZZWORK,
                success=sell_price > 0,
            )
        return BatchPriceResult(prices=prices, failed_ids=failed_ids)


def test_price_cache_refreshes_only_after_entry_ttl_expires():
    from services.price_service import JitaPriceService

    provider = DummyPriceProvider()
    service = JitaPriceService(jita_provider=provider, cache_ttl=7200)

    with patch("services.price_service.time.monotonic", side_effect=[100.0, 7299.0, 7301.0, 7301.5]):
        first = service.get_jita_prices(34).prices[34]
        second = service.get_jita_prices(34).prices[34]
        third = service.get_jita_prices(34).prices[34]

    assert first.sell_price == 1.0
    assert second.sell_price == 1.0
    assert third.sell_price == 2.0
    assert provider.calls == 2


def test_get_price_service_reuses_process_wide_instance_across_calls():
    import services.price_service as price_service_module

    price_service_module._PRICE_SERVICES.clear()
    shared_service = Mock(name="shared_price_service")

    with (
        patch(
            "state.market_state.get_active_market",
            return_value=SimpleNamespace(database_alias="wcmkt"),
        ),
        patch("state.market_state.get_active_market_key", return_value="primary"),
        patch("services.price_service.DatabaseConfig"),
        patch.object(
            price_service_module.JitaPriceService,
            "create_default",
            return_value=shared_service,
        ) as create_default,
    ):
        first = price_service_module.get_price_service()
        second = price_service_module.get_price_service()

    assert first is shared_service
    assert second is shared_service
    assert create_default.call_count == 1
    price_service_module._PRICE_SERVICES.clear()


def test_jita_cache_persists_across_market_switches():
    import services.price_service as price_service_module

    shared_provider = DummyPriceProvider()

    price_service_module._PRICE_SERVICES.clear()
    price_service_module._SHARED_JITA_PRICE_CACHE.clear()

    with (
        patch("services.price_service.DatabaseConfig", return_value=SimpleNamespace()),
        patch("services.price_service.LocalMarketProvider", return_value=Mock()),
        patch("services.price_service.DatabasePriceProvider", return_value=shared_provider),
    ):
        b9_service = price_service_module.get_price_service(
            db_alias="wcmktprod",
            market_key="b9",
        )
        first = b9_service.get_jita_prices(34).prices[34]

        h4_service = price_service_module.get_price_service(
            db_alias="wcmktnorth",
            market_key="4h",
        )
        second = h4_service.get_jita_prices(34).prices[34]

    assert b9_service is not h4_service
    assert first.sell_price == 1.0
    assert second.sell_price == 1.0
    assert shared_provider.calls == 1

    price_service_module._PRICE_SERVICES.clear()
    price_service_module._SHARED_JITA_PRICE_CACHE.clear()


def test_fallback_provider_does_not_merge_partial_results():
    from services.price_service import FallbackPriceProvider

    first_provider = StaticPriceProvider("first", {34: (0.0, 5.0)})
    second_provider = StaticPriceProvider("second", {34: (10.0, 0.0)})
    provider = FallbackPriceProvider([first_provider, second_provider])

    result = provider.get_prices([34]).prices[34]

    assert result.sell_price == 10.0
    assert result.buy_price == 0.0


def test_get_jita_prices_dedupes_uncached_type_ids():
    from services.price_service import JitaPriceService

    provider = DummyPriceProvider()
    service = JitaPriceService(jita_provider=provider, cache_ttl=3600)

    result = service.get_jita_prices([34, 34, 35, 35])

    assert sorted(result.prices) == [34, 35]
    assert provider.calls == 2


def test_default_chain_excludes_live_api_providers():
    """create_default must NOT wire Fuzzwork/Janice into the request path.

    Jita prices come solely from the backend-populated jita_prices table via
    DatabasePriceProvider; live-API fallback was removed to eliminate blocking
    network calls (and per-chunk sleeps) during page renders.
    """
    from types import SimpleNamespace

    from services.price_service import (
        JitaPriceService,
        DatabasePriceProvider,
        FuzzworkProvider,
        JaniceProvider,
    )

    service = JitaPriceService.create_default(
        db_config=SimpleNamespace(), janice_api_key="ignored"
    )
    providers = service._jita_provider._providers

    assert any(isinstance(p, DatabasePriceProvider) for p in providers)
    assert not any(isinstance(p, (FuzzworkProvider, JaniceProvider)) for p in providers)


def test_fuzzwork_provider_chunks_requests_and_sleeps_between_chunks():
    from services.price_service import FuzzworkProvider

    provider = FuzzworkProvider()
    response_payloads = [
        {
            "34": {"sell": {"percentile": 10.0}, "buy": {"percentile": 9.0}},
            "35": {"sell": {"percentile": 20.0}, "buy": {"percentile": 19.0}},
        },
        {
            "36": {"sell": {"percentile": 30.0}, "buy": {"percentile": 29.0}},
            "37": {"sell": {"percentile": 40.0}, "buy": {"percentile": 39.0}},
        },
        {
            "38": {"sell": {"percentile": 50.0}, "buy": {"percentile": 49.0}},
        },
    ]

    responses = []
    for payload in response_payloads:
        response = Mock()
        response.raise_for_status = Mock()
        response.json.return_value = payload
        responses.append(response)

    with (
        patch.object(FuzzworkProvider, "BATCH_SIZE", 2),
        patch.object(FuzzworkProvider, "CHUNK_DELAY_SECONDS", 0.2),
        patch("services.price_service.requests.get", side_effect=responses) as mock_get,
        patch("services.price_service.time.sleep") as mock_sleep,
    ):
        result = provider.get_prices([34, 35, 36, 37, 38])

    assert sorted(result.prices) == [34, 35, 36, 37, 38]
    assert mock_get.call_count == 3
    assert mock_sleep.call_count == 2
    mock_sleep.assert_has_calls([call(0.2), call(0.2)])


def test_pricer_fallback_queries_only_missing_ids_and_caches_results():
    from sqlalchemy import create_engine, text
    import services.price_service as ps

    engine = create_engine("sqlite://")
    with engine.begin() as conn:
        conn.execute(text("CREATE TABLE jita_prices (type_id INTEGER, sell_price REAL, buy_price REAL, last_updated TEXT)"))
        conn.execute(text("INSERT INTO jita_prices VALUES (34, 10, 9, datetime('now'))"))
    response = Mock()
    response.json.return_value = {
        "35": {"sell": {"percentile": "20"}, "buy": {"percentile": "19"}}
    }
    ps._PRICER_JITA_PRICE_CACHE.clear()
    try:
        service = ps.JitaPriceService.create_default(
            SimpleNamespace(engine=engine), allow_api_fallback=True,
        )
        with patch.object(ps.requests, "get", return_value=response) as get:
            first = service.get_jita_prices([34, 35, 35])
            second = service.get_jita_prices([35, 34])
        assert first.prices == second.prices
        assert first.failed_ids == []
        assert first.prices[34].source == ps.PriceSource.JITA_DATABASE
        assert first.prices[35].source == ps.PriceSource.JITA_FUZZWORK
        assert first.prices[35].buy_price == 19
        assert get.call_count == 1
        assert get.call_args.args[0].endswith("types=35")
    finally:
        ps._PRICER_JITA_PRICE_CACHE.clear()
        engine.dispose()


def test_pricer_fallback_isolated_from_database_only_negative_cache():
    import requests
    import services.price_service as ps

    ps._SHARED_JITA_PRICE_CACHE.clear()
    ps._PRICER_JITA_PRICE_CACHE.clear()
    try:
        database_only = ps.JitaPriceService.create_default()
        assert database_only.get_jita_prices(34).prices[34].success is False
        service = ps.JitaPriceService.create_default(allow_api_fallback=True)
        with patch.object(ps.requests, "get", side_effect=requests.Timeout) as get:
            result = service.get_jita_prices([34])
        get.assert_called_once()
        assert result.failed_ids == [34]
        assert not result.prices[34].success
        assert result.to_dict() == {}
    finally:
        ps._SHARED_JITA_PRICE_CACHE.clear()
        ps._PRICER_JITA_PRICE_CACHE.clear()


def test_fuzzwork_malformed_rows_preserve_good_prices_across_chunks():
    from services.price_service import FuzzworkProvider

    def row(sell):
        return {"sell": {"percentile": sell}, "buy": {"percentile": "9"}}

    payloads = [{"34": row("10"), "35": row("not a price")},
                {"36": row("30"), "37": None},
                {"38": row("NaN"), "39": row("Infinity")}]
    responses = []
    for payload in payloads:
        response = Mock()
        response.json.return_value = payload
        responses.append(response)
    with (
        patch.object(FuzzworkProvider, "BATCH_SIZE", 2),
        patch("services.price_service.requests.get", side_effect=responses),
        patch("services.price_service.time.sleep"),
    ):
        result = FuzzworkProvider().get_prices([34, 35, 36, 37, 38, 39])
    assert result.to_dict() == {34: 10, 36: 30}
    assert result.failed_ids == [35, 37, 38, 39]


def test_pricer_fallback_retries_after_network_failure():
    import requests
    import services.price_service as ps

    response = Mock()
    response.json.return_value = {"34": {"sell": {"percentile": "10"}, "buy": {"percentile": "9"}}}
    ps._PRICER_JITA_PRICE_CACHE.clear()
    try:
        service = ps.JitaPriceService.create_default(allow_api_fallback=True)
        with patch.object(ps.requests, "get", side_effect=[requests.Timeout, response]) as get:
            first = service.get_jita_prices([34])
            second = service.get_jita_prices([34])
        assert first.retryable_ids == [34]
        assert first.to_dict() == {}
        assert second.to_dict() == {34: 10}
        assert get.call_count == 2
    finally:
        ps._PRICER_JITA_PRICE_CACHE.clear()


def test_fuzzwork_stops_after_first_failed_chunk():
    import requests
    from services.price_service import FuzzworkProvider

    with (
        patch.object(FuzzworkProvider, "BATCH_SIZE", 2),
        patch("services.price_service.requests.get", side_effect=requests.Timeout) as get,
        patch("services.price_service.time.sleep") as sleep,
    ):
        result = FuzzworkProvider(timeout=1).get_prices([34, 35, 36, 37, 38])
    assert get.call_count == 1
    assert get.call_args.kwargs["timeout"] == 1
    sleep.assert_not_called()
    assert result.failed_ids == [34, 35, 36, 37, 38]
    assert result.retryable_ids == [34, 35, 36, 37, 38]


def _provider(results):
    from services.price_service import BatchPriceResult

    provider = Mock()
    provider.name = "Mock"
    provider.get_prices.return_value = BatchPriceResult(prices=results)
    return provider


def test_fallback_keeps_earlier_buy_only_result():
    from services.price_service import FallbackPriceProvider, PriceResult, PriceSource

    db = _provider({34: PriceResult.success_result(34, 0.0, PriceSource.JITA_DATABASE, 100.0)})
    api = _provider({34: PriceResult.success_result(34, 0.0, PriceSource.JITA_FUZZWORK, 90.0)})
    result = FallbackPriceProvider([db, api]).get_prices([34])
    assert result.prices[34].buy_price == 100.0
    assert result.prices[34].source == PriceSource.JITA_DATABASE


def test_fallback_batch_source_reflects_item_sources():
    from services.price_service import FallbackPriceProvider, PriceResult, PriceSource

    def ok(tid, source):
        return PriceResult.success_result(tid, 10.0, source)

    db = _provider({34: ok(34, PriceSource.JITA_DATABASE)})
    api = _provider({35: ok(35, PriceSource.JITA_FUZZWORK)})
    assert FallbackPriceProvider([db, api]).get_prices([34, 35]).source == PriceSource.MIXED

    api_only = FallbackPriceProvider([_provider({}), api]).get_prices([35])
    assert api_only.source == PriceSource.JITA_FUZZWORK

    none = FallbackPriceProvider([_provider({})]).get_prices([36])
    assert none.source == PriceSource.FALLBACK_ZERO


def test_get_jita_prices_accepts_single_numpy_type_id():
    import numpy as np
    from services.price_service import JitaPriceService

    service = JitaPriceService(jita_provider=DummyPriceProvider())

    assert service.get_jita_prices(np.int64(34)).get_price() == 1.0


def test_get_price_without_type_id_rejects_multi_item_batch():
    import pytest
    from services.price_service import JitaPriceService

    service = JitaPriceService(jita_provider=DummyPriceProvider())

    with pytest.raises(ValueError):
        service.get_jita_prices([34, 35]).get_price()
