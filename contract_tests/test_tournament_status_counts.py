"""Tournament counters/results must share the canonical completion contract."""
from datetime import datetime,timedelta,timezone
from types import SimpleNamespace
import pytest
from custom_components.handballnet.sensors.tournament.tournament_schedule_sensor import HandballTournamentScheduleSensor, _compact

@pytest.mark.parametrize('status', ['live', 'unknown', 'scheduled', 'unrecognized'])
def test_matchday_contract_never_publishes_intermediate_as_final(status):
    item = _compact({'id': 'probe', 'match_status': status, 'homeGoals': 7, 'awayGoals': 4})
    assert item['home_goals'] is None and item['away_goals'] is None
    assert item['match_status'] == (status if status in ('live', 'scheduled') else 'unknown')


@pytest.mark.parametrize('bad', [None, -1, True, False, '0', 0.0, 2.5])
@pytest.mark.parametrize('side', ['homeGoals', 'awayGoals'])
def test_matchday_contract_rejects_invalid_end_result_atomically(bad, side):
    match = {'id': 'probe', 'match_status': 'finished', 'homeGoals': 7, 'awayGoals': 4}
    match[side] = bad
    item = _compact(match)
    assert item['home_goals'] is None and item['away_goals'] is None
    assert item['match_status'] == 'finished'

@pytest.mark.parametrize('home,away', [(0, 0), (7, 4), (0, 4)])
def test_valid_final_score_remains_available(home, away):
    item = _compact({'match_status': 'finished', 'homeGoals': home, 'awayGoals': away})
    assert (item['home_goals'], item['away_goals']) == (home, away)


def test_tournament_splits_by_confirmed_completion_not_elapsed_time():
    future=int((datetime.now(timezone.utc)+timedelta(days=1)).timestamp()*1000)
    matches=[{'id':k,'startsAt':start,'match_status':status} for k,start,status in [
        ('past-planned',1,'scheduled'),('past-live',1,'live'),('past-unknown',1,'unknown'),
        ('done',1,'finished'),('upcoming',future,'scheduled'),('future-done',future,'finished')]]
    sensor=object.__new__(HandballTournamentScheduleSensor)
    sensor.coordinator=SimpleNamespace(data={'tournament':{'matches':matches}},hass=SimpleNamespace(data={}))
    sensor._tournament_id='league'
    upcoming,played=sensor._split()
    assert [m['id'] for m in upcoming]==['upcoming']
    assert [m['id'] for m in played]==['done','future-done']
    assert sensor.state==1
    assert sensor.extra_state_attributes['total_matches']==6
    assert sensor.extra_state_attributes['played_matches']==2
