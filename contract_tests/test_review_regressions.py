"""Durable review regressions: HA import stubs, real loopback HTTP; no Core bootstrap."""
from collections import deque
from datetime import datetime, timedelta, timezone
import json
from types import SimpleNamespace
from aiohttp import web
import pytest
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from custom_components.handballnet import api as api_module, http_client, resource_limits
from custom_components.handballnet.api import HandballNetAPI
from custom_components.handballnet.coordinator import HandballDataUpdateCoordinator
from custom_components.handballnet.diagnostics import async_get_config_entry_diagnostics
from custom_components.handballnet.sensors.team.all_games_sensor import HandballAllGamesSensor
from tests.test_http_client import bootstrap, transport  # noqa:F401
from tests.test_api_cache_identifiers import queue_reply

def client_for(transport, monkeypatch):
    monkeypatch.setattr(api_module, 'async_get_clientsession', lambda _: transport.session)
    return HandballNetAPI(transport.hass)

def entry_for(**data):
    return SimpleNamespace(entry_id='independent', title='Synthetisch', version=1,
                           data=data, options={})

def coordinator_for(transport, monkeypatch, **data):
    client_for(transport, monkeypatch)
    def init_base(self, hass, logger, *, name, update_interval):
        self.hass = hass
        self.update_interval = update_interval
    monkeypatch.setattr(DataUpdateCoordinator, '__init__', init_base)
    entry = entry_for(**data)
    coordinator = HandballDataUpdateCoordinator(transport.hass, entry)
    coordinator.data = {}
    entry.runtime_data = coordinator
    return coordinator, entry

def raw_match(status=None, *, identity='game', phase=42, offset=-30):
    result = {
        'id': identity,
        'date': (datetime.now(timezone.utc)+timedelta(minutes=offset)).isoformat(),
        'local': {'id': 'test', 'name': 'Heim'},
        'visitor': {'id': 'other', 'name': 'Gast'},
        'phase': {'id': phase}, 'result': {'local': 4, 'visitor': 2},
    }
    if status is not None:
        result['status'] = status
    return result

def queue_matches(transport, matches, **kwargs):
    transport.replies.setdefault('/api/new/matches', deque()).append(web.json_response({'data':matches, **kwargs}))

@pytest.mark.asyncio
@pytest.mark.parametrize('budget_kind',['records','bytes'])
async def test_acceptance_cache_budget_failure_must_be_observed(transport,monkeypatch,budget_kind):
    client=client_for(transport,monkeypatch)
    bootstrap(transport)
    queue_matches(transport,[raw_match(identity='one'),raw_match(identity='two')])
    await client.get_team_schedule('test')
    before=client.get_freshness()[0]
    count=len(transport.requests)
    with resource_limits.match_work_budget() as budget:
        if budget_kind=='records':
            budget.records=resource_limits.MAX_RECORDS-1
        else:
            budget.result_bytes=resource_limits.MAX_TOURNAMENT_RESULT_BYTES-1
        budget.check_start()  # The real tournament caller admits this cached read.
        with pytest.raises(http_client.HandballNetHTTPError):
            await client.get_team_schedule('test')
    failed=client.get_freshness()[0]
    print('CACHE_BUDGET_FAILURE',json.dumps({'before':before,'after':failed,'new_requests':len(transport.requests)-count}))
    assert failed['last_attempt_at']==before['last_attempt_at']
    assert failed['last_validated_fetch_at']==before['last_validated_fetch_at']
    assert failed['last_outcome']=='error', 'Cache-Lesefehler wird weiter als erfolgreicher Netzabruf gemeldet'
    assert failed['last_read_source']=='cache'
    assert failed['last_error']=='HandballNetHTTPError'
    assert len(transport.requests)==count
    await client.get_team_schedule('test')
    recovered=client.get_freshness()[0]
    assert recovered['last_outcome']=='cache_hit' and recovered['last_error'] is None
    assert recovered['last_validated_fetch_at']==before['last_validated_fetch_at']

@pytest.mark.asyncio
async def test_acceptance_diagnostics_no_provider_error_response(transport,monkeypatch):
    coordinator,entry=coordinator_for(transport,monkeypatch,entity_type='team',team_id='test')
    bootstrap(transport)
    transport.replies['/api/new/matches']=deque([web.json_response({'success':False,'error':'SYNTHETIC-private-provider-detail'})])
    queue_reply(transport,'get_team_info','test',1)
    with pytest.raises(UpdateFailed) as error:
        await coordinator._async_update_data()
    coordinator.last_update_success=False
    coordinator.last_exception=error.value
    diag=await async_get_config_entry_diagnostics(transport.hass,entry)
    print('DIAGNOSTIC_ERROR_RESPONSE',json.dumps(diag))
    assert 'SYNTHETIC-private-provider-detail' not in json.dumps(diag), 'Responsefehlertext gelangt in exportierte Diagnose'

@pytest.mark.asyncio
async def test_acceptance_tournament_top_level_live_agrees_with_matches(transport,monkeypatch):
    coordinator,entry=coordinator_for(transport,monkeypatch,entity_type='tournament',tournament_id=42)
    bootstrap(transport)
    queue_reply(transport,'get_league_table',42,1)
    queue_reply(transport,'get_team_info','test',1)
    queue_matches(transport,[raw_match({'is_finished':False,'is_live':True})])
    queue_matches(transport,[])
    data=await coordinator._async_update_data()
    live=coordinator._get_live_matches(data['tournament']['matches'])
    print('TOURNAMENT_LIVE_FLAG',json.dumps({'match_status':data['tournament']['matches'][0].get('match_status'),'confirmed_live_count':len(live),'is_live':data['is_live']}))
    assert bool(live)
    assert data['is_live'] is True, 'Turnier-Coordinator meldet trotz bestätigtem Live-Spiel is_live=False'

@pytest.mark.asyncio
@pytest.mark.parametrize('case',['past_live','past_scheduled','past_truthy_unknown','future_finished'])
async def test_acceptance_all_games_cannot_resurrect_rejected_match(transport,monkeypatch,case):
    coordinator,entry=coordinator_for(transport,monkeypatch,entity_type='team',team_id='test')
    bootstrap(transport)
    status={
        'past_live':{'is_live':True,'is_finished':False},
        'past_scheduled':{'short_name':'PEN','is_live':False,'is_finished':False},
        'past_truthy_unknown':{'is_live':'true','is_finished':'false'},
        'future_finished':{'is_finished':True},
    }[case]
    queue_matches(transport,[raw_match(status,offset=60 if case=='future_finished' else -30)])
    queue_reply(transport,'get_team_info','test',1)
    queue_reply(transport,'get_league_table',42,1)
    if case!='future_finished':
        # Baseline's time heuristic also requests events for scheduled/unknown.
        transport.replies['/api/new/matches/game/events']=deque([web.json_response({'data':[]})])
    coordinator.data=await coordinator._async_update_data()
    bucket=coordinator.data['teams']['test']
    sensor=HandballAllGamesSensor(coordinator,entry,'test','Team')
    attrs=sensor.extra_state_attributes
    print('ALL_GAMES_FALLBACK',json.dumps({'case':case,'coordinator_next':bucket['next_match'],'coordinator_last':bucket['last_match'],'sensor_next':attrs['next_match'],'sensor_last':attrs['last_match'],'recent_matches':attrs['recent_matches']}))
    if case=='future_finished':
        assert attrs['next_match'] is None, 'Alle-Spiele-Fallback stellt bereits beendetes Spiel als nächstes wieder her'
        assert sensor.state=='Kein nächstes Spiel'
        assert attrs['upcoming_matches']==[]
    else:
        assert attrs['last_match'] is None, 'Alle-Spiele-Fallback macht vergangenen Anwurf erneut zum letzten Spiel'
        assert attrs['recent_matches']==[], 'Kanonisch unbekannter Status darf nicht über Legacy-Post als Ergebnis gelten'
