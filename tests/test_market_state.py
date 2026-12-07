"""Tests for active market switching."""

from unittest.mock import patch

from state import market_state


def _switch(session_state: dict, new_key: str) -> None:
    configs = {"primary": object(), "deployment": object()}
    with patch.object(market_state.st, "session_state", session_state), \
         patch("settings_service.get_all_market_configs", return_value=configs), \
         patch.object(market_state, "_clear_market_services"), \
         patch.object(market_state, "refresh_market_caches"):
        market_state.set_active_market(new_key)


def test_switching_market_discards_the_pricer_result():
    # The stored result holds the old hub's prices, stock and targets; the
    # Pricer page would show it under the new hub's name.
    session_state = {"active_market_key": "primary", "pricer_result": "old hub result"}

    _switch(session_state, "deployment")

    assert session_state["active_market_key"] == "deployment"
    assert "pricer_result" not in session_state


def test_selecting_the_active_market_keeps_the_pricer_result():
    session_state = {"active_market_key": "primary", "pricer_result": "current result"}

    _switch(session_state, "primary")

    assert session_state["pricer_result"] == "current result"
