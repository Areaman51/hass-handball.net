from datetime import datetime, timezone
from custom_components.handballnet.api import HandballNetAPI
from custom_components.handballnet.coordinator import HandballDataUpdateCoordinator


def test_finished_match_in_current_window_is_never_live():
    coordinator = object.__new__(HandballDataUpdateCoordinator)
    match = {
        "id": "finished",
        "startsAt": int(datetime.now(timezone.utc).timestamp() * 1000),
        "state": "Post",
        "match_status": "finished",
    }
    assert coordinator._get_live_matches([match]) == []


def test_source_booleans_normalize_without_time_guessing():
    client = object.__new__(HandballNetAPI)
    from custom_components.handballnet.utils import HandballNetUtils

    client.utils = HandballNetUtils()
    statuses = [
        ({"is_live": True, "is_finished": False}, "live"),
        ({"is_live": True, "is_finished": True}, "finished"),
        ({"short_name": "PEN", "is_live": False, "is_finished": False}, "scheduled"),
        ({"short_name": "unseen"}, "unknown"),
        ({}, "unknown"),
        ({"is_live": "true", "is_finished": False}, "unknown"),
    ]
    for status, expected in statuses:
        match = client._normalize_match({"status": status}, "test")
        assert match.get("match_status") == expected
