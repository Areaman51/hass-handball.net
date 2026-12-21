/* DOM-double guard for the native horizontally reachable table wrapper. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const {test} = require('node:test');
const registry = new Map();
class Element {
  attachShadow() {
    this.shadowRoot = {innerHTML:'', querySelectorAll(){return [];}};
    return this.shadowRoot;
  }
}
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../custom_components/handballnet/www/handball-tournament-table-card.js'),'utf8'),{HTMLElement:Element,customElements:{define:(n,c)=>registry.set(n,c)},window:{},URL});
function render(rows) {
  const card=new (registry.get('handball-tournament-table-card'))();
  card.setConfig({entity:'sensor.table'});
  card.hass={states:{'sensor.table':{state:'OK',attributes:{table:rows}}}};
  return card.shadowRoot.innerHTML;
}
test('table columns remain reachable through a keyboard-focusable horizontal region',()=>{
  const html=render([{position:1,team_name:'Testteam',points:2}]);
  assert.match(html,/<div class="table-scroll"[^>]*tabindex="0"[^>]*role="region"[^>]*aria-label="[^"]+"[^>]*>\s*<table>/);
  assert.match(html,/\.table-scroll\s*\{[^}]*overflow-x:\s*auto\s*;/);
  assert.match(html,/<\/table>\s*<\/div>/);
  assert.match(html,/<th title="Punkte">Pkt<\/th>/);
});
