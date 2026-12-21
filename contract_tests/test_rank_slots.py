"""Rank-slot semantics with unchanged identity; explicit HA import stubs."""
from types import SimpleNamespace
from custom_components.handballnet.sensors.tournament.tournament_team_position_sensor import HandballTournamentTeamPositionSensor

def row(team,position,logo=None):
    return {'team_id':team,'team_name':'Team '+team,'position':position,'team_logo':logo,'games_played':4,'wins':2,'draws':1,'losses':1,'goals_scored':100,'goals_conceded':90}

def sensor_for(rows,position=2):
    coordinator=SimpleNamespace(data={'tournament':{'table_rows':rows,'team_positions':{r['team_id']:r for r in rows}}},last_update_success=True)
    entry=SimpleNamespace(entry_id='rank-test',data={'tournament_name':'Testliga'})
    initial=next(r for r in rows if r['position']==position)
    return HandballTournamentTeamPositionSensor(coordinator,entry,'league',initial),coordinator

def test_slot_tracks_current_position_not_initial_team():
    sensor,coordinator=sensor_for([row('A',2),row('B',3)])
    identity=sensor._attr_unique_id;name=sensor._attr_name;device=sensor._attr_device_info
    coordinator.data={'tournament':{'table_rows':[row('B',2),row('A',3)],'team_positions':{'A':row('A',3),'B':row('B',2)}}}
    assert sensor.state==2
    assert sensor.extra_state_attributes['team_id']=='B'
    assert sensor._attr_unique_id==identity=='handball_tournament_league_position_2'
    assert sensor._attr_name==name=='Testliga Platz 2' and sensor._attr_device_info==device


def test_slot_never_keeps_a_previous_teams_logo_when_current_team_has_none():
    sensor,coordinator=sensor_for([row('A',2,'https://logos.example/a.png')])
    coordinator.data={'tournament':{'table_rows':[row('B',2)]}}
    assert sensor.extra_state_attributes['team_id']=='B'
    assert sensor.entity_picture is None


def test_missing_or_ambiguous_slot_is_unknown_and_recovers():
    sensor,coordinator=sensor_for([row('A',2)])
    for rows in [[],[row('A',3)],[row('A',2),row('B',2)],[row('A',True)],[row('A','2')]]:
        coordinator.data={'tournament':{'table_rows':rows}}
        assert sensor.state is None
        assert sensor.extra_state_attributes['team_id'] is None
    coordinator.data={'tournament':{'table_rows':[row('C',2)]}}
    assert sensor.state==2 and sensor.extra_state_attributes['team_id']=='C'
