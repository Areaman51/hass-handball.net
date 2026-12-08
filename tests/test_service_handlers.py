"""Exercise real integration handlers at the one-ServiceCall registry boundary."""
from __future__ import annotations

import importlib
import inspect
import sys
from types import ModuleType, SimpleNamespace
from unittest.mock import AsyncMock, Mock, call

import pytest

DOMAIN = "handballnet"
TEAM_ID = "example-team"


@pytest.fixture
async def service_registry(monkeypatch, tmp_path):
    """Run actual setup and retain the callbacks passed to async_register."""
    frontend = ModuleType("homeassistant.components.frontend")
    frontend.add_extra_js_url = Mock()
    monkeypatch.setitem(sys.modules, frontend.__name__, frontend)
    http = ModuleType("homeassistant.components.http")
    monkeypatch.setitem(sys.modules, http.__name__, http)
    registered = {}

    def register(domain, service, handler):
        assert (domain, service) not in registered
        registered[domain, service] = handler

    async def executor(function, *args):
        return function(*args)

    hass = SimpleNamespace(
        config=SimpleNamespace(path=lambda *parts: str(tmp_path.joinpath(*parts))),
        http=SimpleNamespace(register_static_path=Mock()),
        async_add_executor_job=executor,
        services=SimpleNamespace(async_register=register),
        config_entries=SimpleNamespace(
            async_entries=Mock(return_value=[]), async_reload=AsyncMock()
        ),
    )
    integration = importlib.import_module("custom_components.handballnet")
    assert await integration.async_setup(hass, {}) is True
    assert set(registered) == {
        (DOMAIN, "refresh_team_data"),
        (DOMAIN, "diagnose_team"),
        (DOMAIN, "reload_config"),
    }
    return hass, registered


@pytest.mark.asyncio
async def test_registered_refresh_requests_only_first_matching_coordinator(service_registry):
    hass, registered = service_registry
    nonmatching = SimpleNamespace(
        data={"teams": {"other-team": {}}}, async_request_refresh=AsyncMock()
    )
    matching = SimpleNamespace(
        data={"teams": {TEAM_ID: {}}}, async_request_refresh=AsyncMock()
    )
    later_match = SimpleNamespace(
        data={"teams": {TEAM_ID: {}}}, async_request_refresh=AsyncMock()
    )
    hass.config_entries.async_entries.return_value = [
        SimpleNamespace(runtime_data=None),
        SimpleNamespace(runtime_data=nonmatching),
        SimpleNamespace(runtime_data=matching),
        SimpleNamespace(runtime_data=later_match),
    ]
    handler = registered[DOMAIN, "refresh_team_data"]
    assert inspect.iscoroutinefunction(handler)
    await handler(SimpleNamespace(data={"team_id": TEAM_ID}))
    hass.config_entries.async_entries.assert_called_once_with(DOMAIN)
    matching.async_request_refresh.assert_awaited_once_with()
    nonmatching.async_request_refresh.assert_not_awaited()
    later_match.async_request_refresh.assert_not_awaited()
    hass.config_entries.async_reload.assert_not_awaited()


@pytest.mark.asyncio
async def test_registered_diagnose_passes_hass_team_id_and_schedule_to_api(
    service_registry, monkeypatch
):
    hass, registered = service_registry
    schedule = [{"id": "example-match"}]
    api = SimpleNamespace(
        get_team_info=AsyncMock(return_value={"name": "Example Team"}),
        get_team_schedule=AsyncMock(return_value=schedule),
        extract_team_logo_url=Mock(return_value="https://example.invalid/logo.png"),
    )
    api_factory = Mock(return_value=api)
    api_module = importlib.import_module("custom_components.handballnet.api")
    monkeypatch.setattr(api_module, "HandballNetAPI", api_factory)
    handler = registered[DOMAIN, "diagnose_team"]
    assert inspect.iscoroutinefunction(handler)
    await handler(SimpleNamespace(data={"team_id": TEAM_ID}))
    api_factory.assert_called_once_with(hass)
    api.get_team_info.assert_awaited_once_with(TEAM_ID)
    api.get_team_schedule.assert_awaited_once_with(TEAM_ID)
    api.extract_team_logo_url.assert_called_once_with(schedule, TEAM_ID)


@pytest.mark.asyncio
async def test_registered_reload_reloads_all_domain_entries(service_registry):
    hass, registered = service_registry
    hass.config_entries.async_entries.return_value = [
        SimpleNamespace(entry_id="example-entry-a"),
        SimpleNamespace(entry_id="example-entry-b"),
    ]
    handler = registered[DOMAIN, "reload_config"]
    assert inspect.iscoroutinefunction(handler)
    await handler(SimpleNamespace(data={}))
    hass.config_entries.async_entries.assert_called_once_with(DOMAIN)
    assert hass.config_entries.async_reload.await_args_list == [
        call("example-entry-a"), call("example-entry-b")
    ]


@pytest.mark.asyncio
@pytest.mark.parametrize("team_id", ["unknown-team", None])
async def test_registered_refresh_without_matching_team_does_not_refresh(
    service_registry, team_id
):
    hass, registered = service_registry
    coordinators = [
        SimpleNamespace(data=data, async_request_refresh=AsyncMock())
        for data in (None, {}, {"teams": {TEAM_ID: {}}})
    ]
    hass.config_entries.async_entries.return_value = [
        SimpleNamespace(),
        SimpleNamespace(runtime_data=None),
        *(SimpleNamespace(runtime_data=item) for item in coordinators),
    ]
    payload = {} if team_id is None else {"team_id": team_id}
    await registered[DOMAIN, "refresh_team_data"](SimpleNamespace(data=payload))
    hass.config_entries.async_entries.assert_called_once_with(DOMAIN)
    for coordinator in coordinators:
        coordinator.async_request_refresh.assert_not_awaited()
    hass.config_entries.async_reload.assert_not_awaited()


@pytest.mark.asyncio
async def test_registered_diagnose_without_schedule_skips_logo_extraction(
    service_registry, monkeypatch
):
    hass, registered = service_registry
    api = SimpleNamespace(
        get_team_info=AsyncMock(return_value=None),
        get_team_schedule=AsyncMock(return_value=[]),
        extract_team_logo_url=Mock(),
    )
    api_factory = Mock(return_value=api)
    api_module = importlib.import_module("custom_components.handballnet.api")
    monkeypatch.setattr(api_module, "HandballNetAPI", api_factory)
    await registered[DOMAIN, "diagnose_team"](
        SimpleNamespace(data={"team_id": TEAM_ID})
    )
    api_factory.assert_called_once_with(hass)
    api.get_team_info.assert_awaited_once_with(TEAM_ID)
    api.get_team_schedule.assert_awaited_once_with(TEAM_ID)
    api.extract_team_logo_url.assert_not_called()


@pytest.mark.asyncio
@pytest.mark.parametrize("operation", ["get_team_info", "get_team_schedule"])
async def test_registered_diagnose_propagates_api_errors(
    service_registry, monkeypatch, operation
):
    _, registered = service_registry
    error = RuntimeError("example API failure")
    api = SimpleNamespace(
        get_team_info=AsyncMock(return_value={}),
        get_team_schedule=AsyncMock(return_value=[]),
        extract_team_logo_url=Mock(),
    )
    getattr(api, operation).side_effect = error
    api_module = importlib.import_module("custom_components.handballnet.api")
    monkeypatch.setattr(api_module, "HandballNetAPI", Mock(return_value=api))
    with pytest.raises(RuntimeError) as raised:
        await registered[DOMAIN, "diagnose_team"](
            SimpleNamespace(data={"team_id": TEAM_ID})
        )
    assert raised.value is error
    getattr(api, operation).assert_awaited_once_with(TEAM_ID)
    if operation == "get_team_info":
        api.get_team_schedule.assert_not_awaited()
    api.extract_team_logo_url.assert_not_called()


@pytest.mark.asyncio
@pytest.mark.parametrize("service", ["refresh_team_data", "reload_config"])
async def test_registered_entry_services_propagate_errors(service_registry, service):
    hass, registered = service_registry
    error = RuntimeError("example entry failure")
    refresh = AsyncMock(side_effect=error)
    hass.config_entries.async_entries.return_value = [
        SimpleNamespace(
            entry_id="example-entry",
            runtime_data=SimpleNamespace(
                data={"teams": {TEAM_ID: {}}}, async_request_refresh=refresh
            ),
        )
    ]
    hass.config_entries.async_reload.side_effect = error
    with pytest.raises(RuntimeError) as raised:
        await registered[DOMAIN, service](SimpleNamespace(data={"team_id": TEAM_ID}))
    assert raised.value is error
    if service == "refresh_team_data":
        refresh.assert_awaited_once_with()
        hass.config_entries.async_reload.assert_not_awaited()
    else:
        hass.config_entries.async_reload.assert_awaited_once_with("example-entry")
        refresh.assert_not_awaited()
