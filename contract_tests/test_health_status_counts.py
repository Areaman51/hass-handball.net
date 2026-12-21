"""Health must count confirmed finishes, not merely an old kickoff."""
from datetime import datetime,timedelta,timezone
from custom_components.handballnet.coordinator import HandballDataUpdateCoordinator

def test_past_planned_live_and_unknown_are_not_played():
    coordinator=object.__new__(HandballDataUpdateCoordinator)
    future=int((datetime.now(timezone.utc)+timedelta(days=1)).timestamp()*1000)
    matches=[{'id':'planned','startsAt':1,'match_status':'scheduled'},
             {'id':'live','startsAt':1,'match_status':'live'},
             {'id':'unknown','startsAt':1,'match_status':'unknown'},
             {'id':'done','startsAt':1,'match_status':'finished'},
             {'id':'future','startsAt':future,'match_status':'scheduled'}]
    result=coordinator._build_health_data(matches)
    assert result['attributes']['played_matches']==1
    assert result['attributes']['upcoming_matches']==1
    assert result['attributes']['total_matches']==5


def test_future_timestamp_does_not_make_confirmed_live_or_finished_upcoming():
    coordinator=object.__new__(HandballDataUpdateCoordinator)
    future=int((datetime.now(timezone.utc)+timedelta(days=1)).timestamp()*1000)
    result=coordinator._build_health_data([{'startsAt':future,'match_status':'live'},{'startsAt':future,'match_status':'finished'}])
    assert result['attributes']['upcoming_matches']==0
    assert result['attributes']['played_matches']==1
