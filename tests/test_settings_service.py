"""Tests for application settings accessors."""

import pytest

import settings_service


def test_admin_write_target_defaults_to_local_without_admin_section(monkeypatch):
    """Safe default: an unset admin.write_target must not route writes to prod."""
    monkeypatch.setattr(settings_service, "_cached_settings", {}, raising=False)

    settings = settings_service.SettingsService()

    assert settings.admin_write_target == "local"


def test_doctrine_override_returns_none_when_section_absent(monkeypatch):
    monkeypatch.setattr(settings_service, "_cached_settings", {}, raising=False)
    assert settings_service.get_doctrine_override("wcmktnewkeep") is None


def test_doctrine_override_returns_none_when_disabled(monkeypatch):
    monkeypatch.setattr(
        settings_service,
        "_cached_settings",
        {
            "doctrine_override": {
                "doctrine_override_enabled": False,
                "override_market_alias": "wcmktnewkeep",
                "use_market_key": "primary",
            }
        },
        raising=False,
    )
    assert settings_service.get_doctrine_override("wcmktnewkeep") is None


def test_doctrine_override_returns_none_for_alias_mismatch(monkeypatch):
    monkeypatch.setattr(
        settings_service,
        "_cached_settings",
        {
            "doctrine_override": {
                "doctrine_override_enabled": True,
                "override_market_alias": "wcmktnewkeep",
                "use_market_key": "primary",
            }
        },
        raising=False,
    )
    assert settings_service.get_doctrine_override("wcmktprod") is None


def test_doctrine_override_returns_market_key_for_matching_alias(monkeypatch):
    monkeypatch.setattr(
        settings_service,
        "_cached_settings",
        {
            "doctrine_override": {
                "doctrine_override_enabled": True,
                "override_market_alias": "wcmktnewkeep",
                "use_market_key": "primary",
            }
        },
        raising=False,
    )
    assert settings_service.get_doctrine_override("wcmktnewkeep") == "primary"


def test_doctrine_override_raises_when_configured_but_missing_market_key(monkeypatch):
    """Data Integrity Rule: configured-but-malformed must fail loud, not silently drop."""
    monkeypatch.setattr(
        settings_service,
        "_cached_settings",
        {
            "doctrine_override": {
                "doctrine_override_enabled": True,
                "override_market_alias": "wcmktnewkeep",
            }
        },
        raising=False,
    )
    with pytest.raises(ValueError, match="use_market_key"):
        settings_service.get_doctrine_override("wcmktnewkeep")


def test_doctrine_override_raises_when_market_key_is_wrong_type(monkeypatch):
    monkeypatch.setattr(
        settings_service,
        "_cached_settings",
        {
            "doctrine_override": {
                "doctrine_override_enabled": True,
                "override_market_alias": "wcmktnewkeep",
                "use_market_key": 42,
            }
        },
        raising=False,
    )
    with pytest.raises(ValueError, match="use_market_key"):
        settings_service.get_doctrine_override("wcmktnewkeep")


def test_get_periodic_sync_aliases():
    from settings_service import get_periodic_sync_aliases

    aliases = get_periodic_sync_aliases()
    assert aliases == ["build_cost"]


def test_freshness_probe_accessor_removed():
    import settings_service

    assert not hasattr(settings_service, "get_freshness_probe_aliases")


def test_default_material_structure_id_is_none_without_section(monkeypatch):
    monkeypatch.setattr(settings_service, "_cached_settings", {}, raising=False)
    assert settings_service.SettingsService().default_material_structure_id is None


def test_default_material_structure_id_reads_build_costs_section(monkeypatch):
    monkeypatch.setattr(
        settings_service,
        "_cached_settings",
        {"build_costs": {"default_material_structure_id": 1035603743755}},
        raising=False,
    )
    assert settings_service.SettingsService().default_material_structure_id == 1035603743755


def test_no_capital_structure_ids_defaults_to_empty(monkeypatch):
    monkeypatch.setattr(settings_service, "_cached_settings", {}, raising=False)
    assert settings_service.SettingsService().no_capital_structure_ids == frozenset()


def test_no_capital_structure_ids_reads_build_costs_section(monkeypatch):
    monkeypatch.setattr(
        settings_service,
        "_cached_settings",
        {"build_costs": {"no_capital_structure_ids": [1046452498926]}},
        raising=False,
    )
    assert settings_service.SettingsService().no_capital_structure_ids == frozenset({1046452498926})


def test_pricer_above_jita_pct_defaults_to_120_without_section(monkeypatch):
    monkeypatch.setattr(settings_service, "_cached_settings", {}, raising=False)
    assert settings_service.SettingsService().pricer_above_jita_pct == 120


def test_pricer_above_jita_pct_reads_pricer_section(monkeypatch):
    monkeypatch.setattr(
        settings_service, "_cached_settings", {"pricer": {"above_jita_pct": 150}}, raising=False
    )
    assert settings_service.SettingsService().pricer_above_jita_pct == 150
