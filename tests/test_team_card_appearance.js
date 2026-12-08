/* Real card rendering; DOM boundary doubled. Browser pixel checks are separate. */
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const { test } = require("node:test");
class ElementDouble {
  attachShadow() {
    return this.shadowRoot = { innerHTML: "", querySelectorAll() { return []; } };
  }
}
const registry = new Map();
vm.runInContext(fs.readFileSync(path.join(__dirname,
  "../custom_components/handballnet/www/handball-team-card.js"), "utf8"),
vm.createContext({ HTMLElement: ElementDouble, URL, window: {},
  customElements: { define(name, ctor) { registry.set(name, ctor); } } }));
const config = { table_position_entity: "sensor.rank" };
const sensor = { state: "6", attributes: { team_name: "HT NORDERSTEDT", wins: 6,
  draws: 1, losses: 3, games_played: 10, goals_scored: 289, goals_conceded: 263,
  goal_difference: 26, points: 13 } };
function render(appearance) {
  const card = new (registry.get("handball-team-card"))();
  card.setConfig({ ...config, ...(appearance === undefined ? {} : { appearance }) });
  card.hass = { states: { "sensor.rank": sensor } };
  return card;
}

test("screenshot appearance emits its local light/turquoise palette", () => {
  const html = render("screenshot").shadowRoot.innerHTML;
  assert.match(html, /--primary-color:\s*#009bbd/);
  assert.match(html, /--primary-text-color:\s*#222/);
  assert.match(html, /--card-background-color:\s*#fff/);
  assert.match(html, /font-family:\s*Arial,\s*sans-serif/);
});

for (const appearance of ["", "Screenshot", "other", "<script>", false, 1, {}, []]) {
  test(`rejects invalid appearance ${JSON.stringify(appearance)}`, () => {
    assert.throws(() => render(appearance), /appearance/);
  });
}
test("theme appearance remains the default, without screenshot overrides", () => {
  const normal = render().shadowRoot.innerHTML;
  assert.equal(render("theme").shadowRoot.innerHTML, normal);
  assert.equal(render(null).shadowRoot.innerHTML, normal);
  assert.doesNotMatch(normal, /--primary-color:\s*#009bbd/);
});
test("appearance changes no match or ranking markup and mutates no input data", () => {
  const before = JSON.stringify(sensor);
  const markup = html => html.replace(/<style>[\s\S]*?<\/style>/, "");
  assert.equal(markup(render("screenshot").shadowRoot.innerHTML),
    markup(render().shadowRoot.innerHTML));
  assert.equal(JSON.stringify(sensor), before);
});
test("default card markup and CSS preserve the previously installed card", () => {
  const { execFileSync } = require("node:child_process");
  const source = execFileSync("git", ["show",
    "6be48106ec39ba0f0e9f7eecfd28f90365e1612b:custom_components/handballnet/www/handball-team-card.js"], { encoding: "utf8" });
  const oldRegistry = new Map();
  vm.runInContext(source, vm.createContext({ HTMLElement: ElementDouble, URL, window: {},
    customElements: { define(name, ctor) { oldRegistry.set(name, ctor); } } }));
  const oldCard = new (oldRegistry.get("handball-team-card"))();
  oldCard.setConfig(config);
  oldCard.hass = { states: { "sensor.rank": sensor } };
  const normalize = html => html.replace(/\s+/g, " ");
  assert.equal(normalize(render().shadowRoot.innerHTML), normalize(oldCard.shadowRoot.innerHTML));
});
for (const appearance of [undefined, "screenshot"]) {
  test(`editor exposes appearance selection for ${appearance ?? "default"}`, () => {
    const editor = new (registry.get("handball-team-card-editor"))();
    editor.setConfig({ ...config, appearance });
    const html = editor.shadowRoot.innerHTML;
    assert.match(html, /<select[\s\S]*?data-key="appearance"/);
    const selected = appearance ?? "theme";
    assert.match(html, new RegExp(`<option value="${selected}" selected>`));
  });
}

