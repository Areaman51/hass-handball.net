"""Conservative status contract; no clock window fabricates a live result.

Provider sample: provider-status-sample.json contains FIN/is_finished and PEN.
Explicit boolean is_live is part of that same observed source schema.
Unseen codes (including unverified cancellations) remain unknown.
"""


def normalize_source_status(status: object) -> str:
    if not isinstance(status, dict):
        return "unknown"
    if status.get("is_finished") is True:
        return "finished"
    if status.get("is_live") is True and status.get("is_finished") is False:
        return "live"
    if (
        status.get("short_name") == "PEN"
        and status.get("is_live") is False
        and status.get("is_finished") is False
    ):
        return "scheduled"
    return "unknown"


def match_status(match: dict) -> str:
    if "match_status" in match:
        return (
            match["match_status"]
            if match["match_status"] in ("live", "finished", "scheduled")
            else "unknown"
        )
    # Explicit pre-existing normalized fixtures only; never infer from a date.
    return {"Post": "finished", "Live": "live"}.get(match.get("state"), "unknown")


def is_live_match(match: dict) -> bool:
    return match_status(match) == "live"
