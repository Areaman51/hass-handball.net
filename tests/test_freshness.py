"""Freshness: real loopback HTTP; cached data must not fabricate network success."""

from collections import deque
import time
import pytest
from aiohttp import web
from custom_components.handballnet import api as api_module
from custom_components.handballnet.api import HandballNetAPI
from custom_components.handballnet.http_client import HandballNetHTTPError
from tests.test_http_client import bootstrap, transport  # noqa:F401
from tests.test_api_cache_identifiers import CACHE_CASES, queue_reply


def client_for(transport, monkeypatch):
    monkeypatch.setattr(
        api_module, "async_get_clientsession", lambda _: transport.session
    )
    return HandballNetAPI(transport.hass)


@pytest.mark.asyncio
@pytest.mark.parametrize(("method", "cache", "ttl"), CACHE_CASES)
async def test_cache_hit_never_advances_validated_network_success(
    transport, monkeypatch, method, cache, ttl
):
    client = client_for(transport, monkeypatch)
    bootstrap(transport)
    assert hasattr(client, "get_freshness"), (
        "API must expose real source freshness, not entity timestamps"
    )
    assert client.get_freshness() == []
    queue_reply(transport, method, "test", 1)
    await getattr(client, method)("test")
    first = client.get_freshness()[0]
    requests = len(transport.requests)
    assert first["last_validated_fetch_at"] and first["last_read_source"] == "network"
    await getattr(client, method)("test")
    second = client.get_freshness()[0]
    assert second["last_validated_fetch_at"] == first["last_validated_fetch_at"]
    assert second["last_attempt_at"] == first["last_attempt_at"]
    assert second["last_read_source"] == "cache" and second["cache_present"]
    assert second["data_age_seconds"] >= first["data_age_seconds"] >= 0
    assert len(transport.requests) == requests


@pytest.mark.asyncio
@pytest.mark.parametrize(("method", "cache", "ttl"), CACHE_CASES)
async def test_failed_refresh_retains_last_success_and_cached_payload(
    transport, monkeypatch, method, cache, ttl
):
    client = client_for(transport, monkeypatch)
    bootstrap(transport)
    queue_reply(transport, method, "test", 1)
    old = await getattr(client, method)("test")
    first = client.get_freshness()[0]
    getattr(client, cache)["test"] = (time.time() - getattr(client, ttl) - 1, old)
    endpoint = (
        "/api/new/matches"
        if method == "get_team_schedule"
        else "/api/new/standings"
        if method == "get_league_table"
        else "/api/new/teams/test"
    )
    transport.replies[endpoint] = deque(
        [web.Response(status=503, text="PRIVATE-response-body")]
    )
    with pytest.raises(HandballNetHTTPError):
        await getattr(client, method)("test")
    failed = client.get_freshness()[0]
    assert failed["last_validated_fetch_at"] == first["last_validated_fetch_at"]
    assert failed["last_outcome"] == "error" and failed["last_read_source"] == "network"
    assert failed["last_error"] == "HandballNetHTTPError"
    assert "PRIVATE" not in str(failed)
    assert getattr(client, cache)["test"][1] is old
    queue_reply(transport, method, "test", 2)
    assert await getattr(client, method)("test") != old
    assert client.get_freshness()[0]["last_error"] is None


@pytest.mark.asyncio
async def test_diagnostics_observe_api_even_after_coordinator_failure(
    transport, monkeypatch
):
    from types import SimpleNamespace
    from custom_components.handballnet.diagnostics import (
        async_get_config_entry_diagnostics,
    )

    client = client_for(transport, monkeypatch)
    bootstrap(transport)
    queue_reply(transport, "get_team_info", "test", 1)
    await client.get_team_info("test")
    entry = SimpleNamespace(
        title="Test",
        version=1,
        data={},
        options={},
        runtime_data=SimpleNamespace(_api=client, data={}, last_update_success=False),
    )
    data = await async_get_config_entry_diagnostics(transport.hass, entry)
    assert (
        data["api"]["data_freshness"][0]["last_validated_fetch_at"]
        == client.get_freshness()[0]["last_validated_fetch_at"]
    )


@pytest.mark.asyncio
async def test_partial_pagination_failure_does_not_advance_last_success(
    transport, monkeypatch
):
    client = client_for(transport, monkeypatch)
    bootstrap(transport)
    queue_reply(transport, "get_team_schedule", "test", 1)
    old = await client.get_team_schedule("test")
    first = client.get_freshness()[0]
    assert old is not None
    client._team_schedule_cache["test"] = (0.0, old)
    transport.replies["/api/new/matches"] = deque(
        [
            web.json_response(
                {"data": [{"id": "partial"}], "pagination": {"last_page": 2}}
            ),
            web.Response(status=503, text="unavailable"),
        ]
    )
    with pytest.raises(HandballNetHTTPError):
        await client.get_team_schedule("test")
    assert (
        client.get_freshness()[0]["last_validated_fetch_at"]
        == first["last_validated_fetch_at"]
    )
    assert client.get_freshness()[0]["last_outcome"] == "error"
    assert client._team_schedule_cache["test"][1] is old


@pytest.mark.asyncio
async def test_empty_valid_schedule_is_success_not_unknown(transport, monkeypatch):
    client = client_for(transport, monkeypatch)
    bootstrap(transport)
    transport.replies["/api/new/matches"] = deque([web.json_response({"data": []})])
    assert await client.get_team_schedule("test") == []
    row = client.get_freshness()[0]
    assert row["last_validated_fetch_at"] and row["last_outcome"] == "success"


@pytest.mark.asyncio
async def test_cold_error_has_no_invented_previous_success(transport, monkeypatch):
    client = client_for(transport, monkeypatch)
    bootstrap(transport)
    transport.replies["/api/new/teams/test"] = deque([web.Response(status=503)])
    with pytest.raises(HandballNetHTTPError):
        await client.get_team_info("test")
    row = client.get_freshness()[0]
    assert row["last_validated_fetch_at"] is None and row["data_age_seconds"] is None
    assert row["cache_present"] is False


@pytest.mark.asyncio
async def test_observations_are_bounded_and_defensive_snapshots(transport, monkeypatch):
    client = client_for(transport, monkeypatch)
    bootstrap(transport)
    for number in range(140):
        key = f"team-{number}"
        queue_reply(transport, "get_team_info", key, number)
        await client.get_team_info(key)
    snapshot = client.get_freshness()
    assert len(snapshot) == 128
    assert len({(row["source"], row["source_id"]) for row in snapshot}) == 128
    assert (
        sum(row["cache_present"] for row in snapshot)
        == len(client._team_info_cache)
        <= 50
    )
    snapshot[0]["last_outcome"] = "tampered"
    assert client.get_freshness()[0]["last_outcome"] == "success"


@pytest.mark.asyncio
async def test_wall_clock_jumps_do_not_change_data_age(transport, monkeypatch):
    client = client_for(transport, monkeypatch)
    bootstrap(transport)
    queue_reply(transport, "get_team_info", "test", 1)
    await client.get_team_info("test")
    success = next(iter(client._source_observations.values()))["success_monotonic"]
    with monkeypatch.context() as clock:
        clock.setattr(api_module.time, "monotonic", lambda: success + 90.0)
        clock.setattr(api_module.time, "time", lambda: -1e12)
        backwards = client.get_freshness()[0]
        clock.setattr(api_module.time, "time", lambda: 1e12)
        forwards = client.get_freshness()[0]
    assert backwards["data_age_seconds"] == forwards["data_age_seconds"] == 90.0
    assert backwards["last_validated_fetch_at"] == forwards["last_validated_fetch_at"]


@pytest.mark.asyncio
async def test_missing_team_record_is_not_a_validated_data_fetch(
    transport, monkeypatch
):
    client = client_for(transport, monkeypatch)
    bootstrap(transport)
    transport.replies["/api/new/teams/test"] = deque(
        [web.json_response({"data": None})]
    )
    assert await client.get_team_info("test") is None
    observation = client.get_freshness()[0]
    assert observation["last_outcome"] == "unavailable"
    assert observation["last_validated_fetch_at"] is None
    assert observation["data_age_seconds"] is None and not observation["cache_present"]
