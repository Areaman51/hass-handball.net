"""Statistics must not count intermediate scores as final results."""
from custom_components.handballnet.sensors.team.statistics_sensor import HandballStatisticsSensor

def calculate(matches):
    return object.__new__(HandballStatisticsSensor)._calculate_statistics(matches)

def game(status,home=10,away=9,**extra):
    return {'match_status':status,'state':'Post','homeGoals':home,'awayGoals':away,'isHomeMatch':True,**extra}

def test_live_score_with_legacy_post_state_is_not_a_final_win():
    state,attributes=calculate([game('live')])
    assert state=='Noch keine beendeten Spiele'
    assert attributes['finished_matches']==0
    assert attributes['wins']==attributes['draws']==attributes['losses']==0


import pytest
@pytest.mark.parametrize('home,away',[(None,None),(None,2),(2,None),(-1,2),(True,2),('12',2),(2.5,2)])
def test_confirmed_finish_without_valid_scores_never_fabricates_a_draw(home,away):
    state,attributes=calculate([game('finished',home,away)])
    assert state=='Keine auswertbaren Endergebnisse'
    assert attributes['finished_matches']==0
    assert attributes['unscored_finished_matches']==1
    assert attributes['total_matches']==1
    assert attributes['upcoming_matches']==0
    assert attributes['wins']==attributes['draws']==attributes['losses']==0


def test_upcoming_count_excludes_live_and_overdue_matches():
    from datetime import datetime,timedelta,timezone
    future=int((datetime.now(timezone.utc)+timedelta(days=1)).timestamp()*1000)
    _,attributes=calculate([game('live',startsAt=1),game('scheduled',startsAt=1),game('unknown',startsAt=1),game('scheduled',startsAt=future)])
    assert attributes['upcoming_matches']==1
    assert attributes['total_matches']==4
