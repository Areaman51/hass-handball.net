/**
 * handball-tournament-table-card
 *
 * Lovelace card for displaying a handball tournament table.
 *
 * Config:
 *   type: custom:handball-tournament-table-card
 *   entity: sensor.<tournament>_tabelle
 *   title: "Meine Liga"          # optional override
 *   highlight_team: "TSV Foo"    # optional – highlights a specific team row
 *   show_logo: true              # optional, default true
 */
// Escape data at HTML text/quoted-attribute sinks, never generated markup.
function handballTableEsc(value) {
  return String(value ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

// Permit only HTTP(S) or relative logos; block browser URL normalization tricks.
function handballTableLogoUrl(value) {
  if (typeof value !== "string") return "";
  const url = value.trim();
  if (!url || /[\u0000-\u001f\u007f\\]/.test(value) || url.startsWith("//")) return "";
  if (/^[a-z][a-z\d+.-]*:/i.test(url) && !/^https?:\/\//i.test(url)) return "";
  try {
    const parsed = new URL(url, "https://handball-card.invalid/");
    return parsed.protocol === "http:" || parsed.protocol === "https:" ? url : "";
  } catch {
    return "";
  }
}

class HandballTournamentTableCard extends HTMLElement {
  constructor() {
    super();
    HandballTournamentTableCard._instances =
      (HandballTournamentTableCard._instances || 0) + 1;
    this._instanceNo = HandballTournamentTableCard._instances;
    this._domWrites = 0;
    this._hassUpdates = 0;
  }

  // Optional "debug: true": shows how often the card element is created,
  // how often hass is pushed and how often the DOM is actually rewritten.
  _updateDebug() {
    if (!this._config?.debug || !this.shadowRoot) return;
    let el = this.shadowRoot.querySelector(".hb-debug");
    if (!el) {
      el = document.createElement("div");
      el.className = "hb-debug";
      el.style.cssText =
        "font:11px monospace;padding:4px 16px;color:var(--secondary-text-color)";
      this.shadowRoot.appendChild(el);
    }
    el.textContent = `Debug · Instanz #${this._instanceNo} · DOM-Writes ${this._domWrites} · hass-Updates ${this._hassUpdates}`;
  }

  static async getConfigElement() {
    return document.createElement("handball-tournament-table-card-editor");
  }

  static getStubConfig() {
    return { entity: "sensor.handball_tournament_table" };
  }

  setConfig(config) {
    if (!config.entity) {
      throw new Error("handball-tournament-table-card: 'entity' is required");
    }
    if (config.logo_overrides != null &&
        (typeof config.logo_overrides !== "object" || Array.isArray(config.logo_overrides))) {
      throw new Error("logo_overrides must be a mapping of team names to image URLs");
    }
    this._logoOverrides = new Map(Object.entries(config.logo_overrides || {}).map(
      ([name, url]) => [name.trim().replace(/\s+/g, " ").toLowerCase(), handballTableLogoUrl(url)]
    ));
    if (this._failedLogos?.size) this._lastHtml = null;
    this._failedLogos = new Set();
    this._logoCandidates = new Map();
    this._centralLogos = new Map();
    this._centralRevisionKey = null;
    this._centralRevisions = [];
    this._config = config;
    this._rendered = false;
    if (!this.shadowRoot) {
      this.attachShadow({ mode: "open" });
    }
  }

  set hass(hass) {
    this._hass = hass;
    const centralChanged = this._readCentralLogos([hass.states[this._config.entity]]);
    // hass is pushed on every state change in the whole instance. Re-rendering
    // innerHTML each time recreates all <img> tags and makes the logos flicker,
    // so only render when the watched entity actually changed.
    this._hassUpdates += 1;
    const stateObj = hass.states[this._config?.entity];
    if (!centralChanged && this._rendered && stateObj === this._lastStateObj) {
      this._updateDebug();
      return;
    }
    this._lastStateObj = stateObj;
    this._render();
    this._rendered = true;
  }

  _render() {
    // Build the markup and only touch the DOM when it actually differs.
    // Re-assigning identical innerHTML recreates every <img> and makes the
    // team logos flicker, even if the entity state object was replaced
    // with identical content.
    this._html = null;
    this._buildRender();
    if (this._html !== null && this._html !== this._lastHtml) {
      this.shadowRoot.innerHTML = this._html;
      this._bindLogoErrors(this.shadowRoot);
      this._lastHtml = this._html;
      this._domWrites += 1;
    }
    this._updateDebug();
  }

  _readCentralLogos(states) {
    const next = new Map();
    const revisions = states.map((state, index) => {
      const attrs = state?.attributes;
      const map = attrs?.handballnet_logo_overrides;
      if (!map || typeof map !== "object" || Array.isArray(map)) return this._centralRevisions[index] ?? null;
      for (const [name, value] of Object.entries(map)) {
        const key = name.trim().replace(/\s+/g, " ").toLowerCase();
        const url = handballTableLogoUrl(value);
        if (key && url && !next.has(key)) next.set(key, url);
      }
      return Number.isInteger(attrs.handballnet_logo_revision)
        ? attrs.handballnet_logo_revision : this._centralRevisions[index] ?? null;
    });
    const revisionKey = JSON.stringify(revisions);
    const revisionChanged = this._centralRevisionKey !== revisionKey;
    let changed = revisionChanged;
    // Release only candidates belonging to edited names; unrelated failures survive.
    for (const key of new Set([...this._centralLogos.keys(), ...next.keys()])) {
      if (!revisionChanged && this._centralLogos.get(key) === next.get(key)) continue;
      changed = true;
      for (const url of this._logoCandidates.get(key) || []) {
        if (this._failedLogos.delete(url)) this._lastHtml = null;
      }
    }
    this._centralLogos = next;
    this._centralRevisionKey = revisionKey;
    this._centralRevisions = revisions;
    return changed;
  }

  _logoFor(name, apiLogo) {
    const key = String(name || "").trim().replace(/\s+/g, " ").toLowerCase();
    const api = handballTableLogoUrl(apiLogo);
    const replacement = this._logoOverrides.get(key);
    const central = this._centralLogos.get(key);
    const candidates = this._logoCandidates.get(key) || new Set();
    for (const url of [replacement, central, api]) if (url) candidates.add(url);
    this._logoCandidates.set(key, candidates);
    return { central, api, url: [replacement, central, api].find(url => url && !this._failedLogos.has(url)) || "" };
  }

  _bindLogoErrors(root) {
    for (const img of root.querySelectorAll("img")) {
      img.addEventListener("error", () => {
        const failed = img.getAttribute("src");
        if (!failed) return;
        this._failedLogos.add(failed);
        const central = handballTableLogoUrl(img.getAttribute("data-central-logo"));
        const api = handballTableLogoUrl(img.getAttribute("data-api-logo"));
        const next = [central, api].find(url => url && !this._failedLogos.has(url));
        if (next) {
          img.setAttribute("src", next);
        } else {
          img.style.visibility = "hidden";
          img.removeAttribute("src");
        }
      });
    }
  }

  _buildRender() {
    if (!this._hass || !this._config) return;

    let stateObj = this._hass.states[this._config.entity];
    if (!stateObj && this._config.entity === this.constructor.getStubConfig().entity) {
      stateObj = {
        attributes: {
          tournament_name: "Oberliga Nord",
          organization: "HBFV",
          tournament_acronym: "OLN",
          table: [
            {
              position: 1,
              team_name: "SV Hafen",
              games_played: 18,
              wins: 15,
              draws: 1,
              losses: 2,
              goals_scored: 542,
              goals_conceded: 488,
              goal_difference: 54,
              points: "31:5",
              promoted: true,
            },
            {
              position: 2,
              team_name: "TSV Musterstadt",
              games_played: 18,
              wins: 13,
              draws: 2,
              losses: 3,
              goals_scored: 531,
              goals_conceded: 497,
              goal_difference: 34,
              points: "28:8",
            },
            {
              position: 3,
              team_name: "TV Nordstadt",
              games_played: 18,
              wins: 10,
              draws: 2,
              losses: 6,
              goals_scored: 510,
              goals_conceded: 503,
              goal_difference: 7,
              points: "22:14",
            },
            {
              position: 12,
              team_name: "HSG Tal",
              games_played: 18,
              wins: 2,
              draws: 1,
              losses: 15,
              goals_scored: 461,
              goals_conceded: 575,
              goal_difference: -114,
              points: "5:31",
              relegated: true,
            },
          ],
        },
      };
    }

    if (!stateObj) {
      this._html = `
        <ha-card>
          <div style="padding:16px;color:var(--error-color)">
            Entity <code>${handballTableEsc(this._config.entity)}</code> not found.
          </div>
        </ha-card>`;
      return;
    }

    const attrs = stateObj.attributes;
    const table = attrs.table || [];
    const tournamentName =
      this._config.title || attrs.tournament_name || "Tabelle";
    const highlightTeam = this._config.highlight_team || null;
    const showLogo = this._config.show_logo !== false;

    const rows = table
      .map((row) => {
        const isHighlighted =
          highlightTeam &&
          row.team_name &&
          row.team_name.trim().toLowerCase() ===
            highlightTeam.trim().toLowerCase();
        const promoted = row.promoted;
        const relegated = row.relegated;

        let rowClass = "table-row";
        if (isHighlighted) rowClass += " highlighted";
        else if (promoted) rowClass += " promoted";
        else if (relegated) rowClass += " relegated";

        const { url: logo, api, central } = this._logoFor(row.team_name, row.team_logo);
        const logoHtml =
          showLogo && logo
            ? `<img src="${handballTableEsc(logo)}" data-api-logo="${handballTableEsc(api)}" data-central-logo="${handballTableEsc(central)}" alt="" class="team-logo" width="20" height="20" decoding="sync">`
            : `<span class="team-logo-placeholder"></span>`;

        const rawDiff = Number(row.goal_difference);
        const goalDiff = isNaN(rawDiff)
          ? row.goal_difference
          : rawDiff > 0
          ? `+${rawDiff}`
          : rawDiff;

        return `
          <tr class="${rowClass}">
            <td class="pos">${handballTableEsc(row.position)}</td>
            <td class="team">
              ${showLogo ? logoHtml : ""}
              <span class="team-name">${handballTableEsc(row.team_name || "–")}</span>
            </td>
            <td>${handballTableEsc(row.games_played ?? "–")}</td>
            <td class="wins">${handballTableEsc(row.wins ?? "–")}</td>
            <td class="draws">${handballTableEsc(row.draws ?? "–")}</td>
            <td class="losses">${handballTableEsc(row.losses ?? "–")}</td>
            <td class="goals">${handballTableEsc(row.goals_scored ?? "–")}:${
          handballTableEsc(row.goals_conceded ?? "–")
        }</td>
            <td class="td ${rawDiff > 0 ? "positive" : rawDiff < 0 ? "negative" : ""}">${handballTableEsc(goalDiff)}</td>
            <td class="points">${handballTableEsc(row.points ?? "–")}</td>
          </tr>`;
      })
      .join("");

    const emptyRow = `
      <tr>
        <td colspan="9" class="empty">Keine Tabellendaten verfügbar</td>
      </tr>`;

    const subtitle = [attrs.organization, attrs.tournament_acronym]
      .filter(Boolean)
      .join(" · ");

    this._html = `
      <style>
        :host { display: block; min-width: 0; }
        ha-card { overflow: hidden; }

        .table-scroll {
          max-width: 100%;
          overflow-x: auto;
          overscroll-behavior-x: contain;
        }

        .card-header {
          padding: 12px 16px 10px;
          border-bottom: 1px solid var(--divider-color, rgba(0,0,0,0.1));
        }
        .card-header h2 {
          margin: 0 0 2px;
          font-size: 1rem;
          font-weight: 500;
          color: var(--primary-text-color);
        }
        .card-header .subtitle {
          font-size: 0.72rem;
          color: var(--secondary-text-color);
        }

        table {
          width: 100%;
          border-collapse: collapse;
          font-size: 0.82rem;
        }
        thead th {
          padding: 5px 4px;
          text-align: center;
          color: var(--secondary-text-color);
          font-weight: 500;
          font-size: 0.7rem;
          border-bottom: 2px solid var(--divider-color, rgba(0,0,0,0.15));
          user-select: none;
        }
        thead th.team-col {
          text-align: left;
          padding-left: ${showLogo ? "6px" : "8px"};
        }

        tbody tr {
          border-bottom: 1px solid var(--divider-color, rgba(0,0,0,0.06));
        }
        tbody tr:last-child { border-bottom: none; }

        td {
          padding: 5px 4px;
          text-align: center;
          color: var(--primary-text-color);
        }
        td.pos {
          color: var(--secondary-text-color);
          width: 24px;
          font-variant-numeric: tabular-nums;
        }
        td.team {
          text-align: left;
          padding-left: 4px;
          display: flex;
          align-items: center;
          gap: 6px;
        }
        td.points {
          font-weight: 700;
          font-variant-numeric: tabular-nums;
        }
        td.goals {
          font-variant-numeric: tabular-nums;
          white-space: nowrap;
        }
        td.td {
          font-variant-numeric: tabular-nums;
        }
        td.td.positive { color: #4caf50; }
        td.td.negative { color: #f44336; }
        td.wins  { color: #4caf50; }
        td.losses { color: #f44336; }

        .team-logo {
          width: 20px;
          height: 20px;
          object-fit: contain;
          flex-shrink: 0;
          vertical-align: middle;
        }
        .team-logo-placeholder {
          display: inline-block;
          width: 20px;
          height: 20px;
          flex-shrink: 0;
        }
        .team-name {
          white-space: nowrap;
          overflow: hidden;
          text-overflow: ellipsis;
          max-width: 160px;
        }

        tr.highlighted td {
          background: var(--primary-color, #03a9f4);
          color: var(--text-primary-color, #fff) !important;
        }
        tr.promoted {
          box-shadow: inset 3px 0 0 #4caf50;
        }
        tr.relegated {
          box-shadow: inset 3px 0 0 #f44336;
        }

        td.empty {
          text-align: center;
          padding: 20px;
          color: var(--secondary-text-color);
        }
      </style>
      <ha-card>
        <div class="card-header">
          <h2>${handballTableEsc(tournamentName)}</h2>
          ${subtitle ? `<div class="subtitle">${handballTableEsc(subtitle)}</div>` : ""}
        </div>
        <div class="table-scroll" tabindex="0" role="region" aria-label="Ligatabelle horizontal scrollen">
        <table>
          <thead>
            <tr>
              <th>#</th>
              <th class="team-col">Mannschaft</th>
              <th title="Spiele gespielt">Sp</th>
              <th title="Siege">S</th>
              <th title="Unentschieden">U</th>
              <th title="Niederlagen">N</th>
              <th title="Tore">Tore</th>
              <th title="Tordifferenz">TD</th>
              <th title="Punkte">Pkt</th>
            </tr>
          </thead>
          <tbody>
            ${rows || emptyRow}
          </tbody>
        </table>
        </div>
      </ha-card>`;
  }

  getCardSize() {
    const table =
      this._hass?.states[this._config?.entity]?.attributes?.table || [];
    return Math.max(3, table.length + 2);
  }
}

customElements.define(
  "handball-tournament-table-card",
  HandballTournamentTableCard
);

class HandballTournamentTableCardEditor extends HTMLElement {
  setConfig(config) {
    this._config = { ...config };
    this._render();
  }

  set hass(hass) {
    this._hass = hass;
    this._render();
  }

  _onValueChanged(ev) {
    const target = ev.target;
    const key = target?.dataset?.key;
    if (!key) return;

    const config = { ...this._config };
    let value;

    if (target.type === "checkbox") {
      value = target.checked;
    } else {
      value = target.value?.trim();
    }

    if (key === "show_logo") {
      if (value === true) {
        delete config.show_logo;
      } else {
        config.show_logo = false;
      }
    } else if (value) {
      config[key] = value;
    } else {
      delete config[key];
    }

    this._config = config;
    this.dispatchEvent(
      new CustomEvent("config-changed", {
        detail: { config },
        bubbles: true,
        composed: true,
      })
    );
  }

  _render() {
    if (!this.shadowRoot) {
      this.attachShadow({ mode: "open" });
    }

    const sensorEntities = Object.keys(this._hass?.states || {})
      .filter((entityId) => entityId.startsWith("sensor."))
      .sort((a, b) => a.localeCompare(b));

    this.shadowRoot.innerHTML = `
      <style>
        :host {
          display: block;
        }
        .grid {
          display: grid;
          gap: 12px;
        }
        .field {
          display: grid;
          gap: 4px;
        }
        label {
          font-size: 0.78rem;
          color: var(--secondary-text-color);
        }
        input[type="text"] {
          font: inherit;
          color: var(--primary-text-color);
          background: var(--card-background-color);
          border: 1px solid var(--divider-color, rgba(0, 0, 0, 0.2));
          border-radius: 8px;
          padding: 8px 10px;
          box-sizing: border-box;
          width: 100%;
        }
        .checkbox-row {
          display: flex;
          align-items: center;
          gap: 8px;
        }
        .checkbox-row label {
          color: var(--primary-text-color);
        }
      </style>
      <div class="grid">
        <div class="field">
          <label for="entity">Entity: Tabelle</label>
          <input
            id="entity"
            type="text"
            data-key="entity"
            value="${handballTableEsc(this._config?.entity ?? "")}"
            list="tournament-sensor-entities"
            placeholder="sensor.mein_turnier_tabelle"
          />
        </div>

        <div class="field">
          <label for="title">Titel (optional)</label>
          <input
            id="title"
            type="text"
            data-key="title"
            value="${handballTableEsc(this._config?.title ?? "")}"
            placeholder="z. B. Oberliga Nord"
          />
        </div>

        <div class="field">
          <label for="highlight_team">Team hervorheben (optional)</label>
          <input
            id="highlight_team"
            type="text"
            data-key="highlight_team"
            value="${handballTableEsc(this._config?.highlight_team ?? "")}"
            placeholder="z. B. TSV Musterstadt"
          />
        </div>

        <div class="checkbox-row">
          <input
            id="show_logo"
            type="checkbox"
            data-key="show_logo"
            ${this._config?.show_logo !== false ? "checked" : ""}
          />
          <label for="show_logo">Team-Logos anzeigen</label>
        </div>
      </div>
      <datalist id="tournament-sensor-entities">
        ${sensorEntities.map((entityId) => `<option value="${handballTableEsc(entityId)}"></option>`).join("")}
      </datalist>
    `;

    this.shadowRoot.querySelectorAll("input").forEach((input) => {
      input.addEventListener("change", this._onValueChanged.bind(this));
    });
  }
}

customElements.define(
  "handball-tournament-table-card-editor",
  HandballTournamentTableCardEditor
);

window.customCards = window.customCards || [];
window.customCards.push({
  type: "handball-tournament-table-card",
  name: "Handball: Turnier Tabelle",
  description:
    "Zeigt die Tabelle eines Handball-Turniers (sensor.*_tabelle) an.",
  preview: true,
});
