/* Run with: node --test tests/test_team_card_rank.js (DOM boundary doubled). */
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const { test } = require("node:test");

class ElementDouble {
  attachShadow() {
    this.shadowRoot = {
      writes: 0,
      _html: "",
      set innerHTML(value) { this._html = value; this.writes++; },
      get innerHTML() { return this._html; },
      querySelectorAll() { return []; },
    };
    return this.shadowRoot;
  }
}
const registry = new Map();
const context = vm.createContext({
  HTMLElement: ElementDouble,
  customElements: { define(name, ctor) { registry.set(name, ctor); } },
  window: {}, URL,
});
vm.runInContext(fs.readFileSync(path.join(__dirname,
  "../custom_components/handballnet/www/handball-team-card.js"), "utf8"), context);

// Shape produced by HandballTablePositionSensor: rank is state, not an attribute.
function fixture(state = "6") {
  return { state, attributes: {
    team_name: "HT NORDERSTEDT", points: 13, games_played: 10,
    wins: 6, draws: 1, losses: 3, goals_scored: 289,
    goals_conceded: 263, goal_difference: 26,
  } };
}
function render(sensor) {
  const card = new (registry.get("handball-team-card"))();
  card.setConfig({ table_position_entity: "sensor.team_rank" });
  card.hass = { states: { "sensor.team_rank": sensor } };
  return card;
}

test("team card renders rank from the real sensor state without position attribute", () => {
  const sensor = fixture();
  assert.equal(Object.hasOwn(sensor.attributes, "position"), false);
  const before = JSON.stringify(sensor);
  const html = render(sensor).shadowRoot.innerHTML;
  assert.match(html, /<span class="rank-num">6<\/span>/);
  assert.match(html, /<div class="section-title">Tabellenplatz<\/div>/);
  assert.match(html, /<span class="wdl-num">6<\/span>/);
  assert.match(html, /<span class="meta-val points-val">13<\/span>/);
  assert.equal(JSON.stringify(sensor), before, "rendering must not mutate source data");
});

// A present but unusable sensor state must not fall back to stale attributes.
const invalidStates = [
  "unknown", "unavailable", "", " ", "0", "-1", "1.5", "6junk",
  "NaN", "Infinity", "1e1", "0x6", 0, -1, 1.5, NaN, Infinity,
  true, {}, [], Number.MAX_SAFE_INTEGER + 1, '<svg/onload=alert(1)>',
];
for (const state of invalidStates) {
  test(`team card hides invalid primary rank ${typeof state}:${String(state)}`, () => {
    const sensor = fixture(state);
    sensor.attributes.position = 6;
    const html = render(sensor).shadowRoot.innerHTML;
    assert.doesNotMatch(html, /<span class="rank-num">/);
    assert.doesNotMatch(html, /<div class="section-title">Tabellenplatz<\/div>/);
    assert.doesNotMatch(html, /<svg\b/);
  });
}

for (const state of [1, 14, Number.MAX_SAFE_INTEGER, " 6 ", "06"]) {
  test(`team card accepts positive whole primary rank ${typeof state}:${state}`, () => {
    const html = render(fixture(state)).shadowRoot.innerHTML;
    assert.ok(html.includes(`<span class="rank-num">${Number(state)}</span>`));
  });
}

test("primary sensor state wins over a conflicting legacy position attribute", () => {
  const sensor = fixture("6");
  sensor.attributes.position = 3;
  const html = render(sensor).shadowRoot.innerHTML;
  assert.match(html, /<span class="rank-num">6<\/span>/);
  assert.doesNotMatch(html, /<span class="rank-num">3<\/span>/);
});

for (const state of [undefined, null]) {
  test(`attribute-only legacy fixture still renders when primary state is ${state}`, () => {
    const sensor = fixture();
    if (state === undefined) delete sensor.state;
    else sensor.state = state;
    sensor.attributes.position = 3;
    assert.match(render(sensor).shadowRoot.innerHTML, /<span class="rank-num">3<\/span>/);
  });
}
for (const position of invalidStates) {
  test(`team card rejects malformed attribute-only rank ${typeof position}:${String(position)}`, () => {
    const sensor = fixture();
    delete sensor.state;
    sensor.attributes.position = position;
    const html = render(sensor).shadowRoot.innerHTML;
    assert.doesNotMatch(html, /<span class="rank-num">/);
    assert.doesNotMatch(html, /<svg\b/);
  });
}

test("rank transitions, unavailability and recovery update through hass setter", () => {
  const card = render(fixture("6"));
  const update = state => { card.hass = { states: { "sensor.team_rank": fixture(state) } }; };
  update("7");
  assert.match(card.shadowRoot.innerHTML, /<span class="rank-num">7<\/span>/);
  assert.equal(card.shadowRoot.writes, 2);
  update("unavailable");
  assert.doesNotMatch(card.shadowRoot.innerHTML, /<span class="rank-num">/);
  assert.ok(!card.shadowRoot.innerHTML.includes("SG Musterstadt"));
  assert.equal(card.shadowRoot.writes, 3);
  update("6");
  assert.match(card.shadowRoot.innerHTML, /<span class="rank-num">6<\/span>/);
  assert.equal(card.shadowRoot.writes, 4);
});

test("equal new state objects keep existing DOM instead of flickering logos", () => {
  const card = render(fixture("6"));
  card.hass = { states: { "sensor.team_rank": fixture("6") } };
  assert.equal(card.shadowRoot.writes, 1);
});

test("existing all-missing demo remains supported", () => {
  assert.match(render(undefined).shadowRoot.innerHTML, /<span class="rank-num">3<\/span>/);
});
