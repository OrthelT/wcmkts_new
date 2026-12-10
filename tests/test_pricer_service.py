"""Tests for multilingual SDE item resolution in the Pricer service."""

from unittest.mock import Mock

from sqlalchemy import create_engine, text


def _build_lookup_service():
    from services.pricer_service import SDELookupService

    engine = create_engine("sqlite:///:memory:")
    with engine.begin() as conn:
        conn.execute(text(
            "CREATE TABLE sdetypes ("
            " typeID INTEGER PRIMARY KEY,"
            " typeName TEXT,"
            " groupName TEXT,"
            " categoryName TEXT,"
            " volume REAL,"
            " repackagedVolume REAL)"
        ))
        conn.execute(text(
            "CREATE TABLE localizations ("
            " type_id INTEGER,"
            " language TEXT,"
            " type_name TEXT)"
        ))
        conn.execute(text(
            "INSERT INTO sdetypes VALUES "
            " (18, 'Plagioclase', 'Ore', 'Asteroid', 0.35, NULL),"
            " (34, 'Tritanium', 'Mineral', 'Material', 0.01, NULL),"
            " (587, 'Rifter', 'Frigate', 'Ship', 27289.0, 2500.0),"
            " (33440, '''Arbalest'' Rapid Heavy Missile Launcher I',"
            "  'Missile Launcher Rapid Heavy', 'Module', 10.0, NULL)"
        ))
        conn.execute(text(
            "INSERT INTO localizations VALUES "
            " (18, 'zh', '斜长岩'),"
            " (18, 'ko', '사장석'),"
            " (34, 'zh', '三钛合金')"
        ))

    mock_db = Mock()
    type(mock_db).engine = engine
    return SDELookupService(mock_db)


def test_resolve_item_matches_exact_localized_name():
    service = _build_lookup_service()

    result = service.resolve_item("斜长岩")

    assert result is not None
    assert result["type_id"] == 18
    assert result["type_name"] == "Plagioclase"


def test_resolve_item_matches_localized_prefix():
    service = _build_lookup_service()

    result = service.resolve_item("三钛")

    assert result is not None
    assert result["type_id"] == 34
    assert result["type_name"] == "Tritanium"


def test_resolve_item_restores_dropped_leading_quote():
    # Spreadsheets hide a leading ' as a text marker, so pasted names lose it.
    service = _build_lookup_service()

    result = service.resolve_item("Arbalest' Rapid Heavy Missile Launcher I")

    assert result is not None
    assert result["type_id"] == 33440


def test_resolve_item_does_not_prepend_quote_without_inner_quote():
    service = _build_lookup_service()

    assert service.resolve_item("Unknown Item") is None


def test_resolve_item_prefers_repackaged_volume():
    service = _build_lookup_service()

    assert service.resolve_item("Rifter")["volume"] == 2500.0
    assert service.resolve_item("Tritanium")["volume"] == 0.01


def _build_pricer_service(sde_engine):
    from services.pricer_service import PricerService

    sde_db = Mock()
    type(sde_db).engine = sde_engine
    return PricerService(sde_db, Mock(), Mock(), Mock())


def test_get_market_type_ids_excludes_types_without_market_group():
    engine = create_engine("sqlite:///:memory:")
    with engine.begin() as conn:
        conn.execute(text("CREATE TABLE invTypes (typeID INTEGER, marketGroupID INTEGER)"))
        conn.execute(text("INSERT INTO invTypes VALUES (34, 1857), (99, NULL)"))

    service = _build_pricer_service(engine)

    assert service.get_market_type_ids([34, 99, 12345]) == {34}


def test_get_market_type_ids_returns_none_when_lookup_fails():
    service = _build_pricer_service(create_engine("sqlite:///:memory:"))

    assert service.get_market_type_ids([34]) is None
