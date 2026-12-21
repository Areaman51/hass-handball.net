# Changelog

## 0.2.1 – 21. Dezember 2026

### Wartungskorrekturen

- Ligatabelle horizontal scrollbar und fokussierbar, ohne entfernte Spalten oder künstlich verkleinerte Schrift.
- Bestehende Platzsensoren als echte Rangslots: Attribute folgen dem aktuellen Tabellenplatz, fehlende/mehrdeutige Rangpositionen bleiben unbekannt. IDs, gespeicherte Namen und Gerätebezug bleiben erhalten; Verbraucher vor dem Update auf die geänderte Teamzuordnung prüfen.
- Health und Ligaspielplan zählen bestätigte Abschlüsse statt bloß vergangener Anwurfzeiten. Teamstatistik verwendet nur bestätigte, vollständig gültige Endtorpaare; unverwertbare Abschlüsse werden separat ausgewiesen, nicht als0:0 erfunden.
- Kompakte Spieltagsdaten behalten den kanonischen Status. Zwischenstände oder ungültige/fehlende Torpaare erscheinen nicht mehr als normale Endresultate; die unveränderte Spielplankarte zeigt dann die Anwurfzeit. Keine neue Live-Zwischenstandsanzeige.

### Release und Prüfung

Die zuvor auf `main` veröffentlichten Wartungskorrekturen sind jetzt als reguläres `v0.2.1` versioniert. Die Python-/Kartenbytes sind unabhängig reviewt, nativ auf HA2026.12.3 und nach gezieltem Liveeinbau technisch sowie in der eigenen Nutzeransicht abgenommen. Gegenüber diesen abgenommenen Programmbytes ändern die Releasevorbereitungen nur die Manifestversion und Dokumentation. Details und Testgrenzen im [Prüfstand](docs/pruefstand.md).

Vor Aktualisierung sichern, bestehende Einträge und IDs erhalten, nach Integrationsupdate HA neu starten und das Frontend vollständig neu laden. Diese Veröffentlichung führt selbst keine Installation oder weiteren Neustart auf vorhandenen Instanzen aus. Keine Abhängigkeits-, Options-, Logo- oder Workflowänderung; die bisherigen Tags bleiben unverändert. Kein vollständiger Installer-/Migrations-/Sicherheitsnachweis.

## 0.2.0 – 8. Dezember 2026

### Datenfrische und Spielstatus

- Begrenzte quellenbezogene Frischebeobachtung: tatsächlicher Abschluss vollständig validierter Netzwerkabrufe, Cachetreffer, Fehler und monotones Datenalter getrennt. Sichtbar in Diagnose und zugeordneten Team-Health-Attributen; keine erfundene Provideränderungszeit und kein neuer Hintergrundpoller.
- Gemeinsamer konservativer `match_status` aus expliziten Providerflags statt zeitbasiertem LIVE-Beweis. Coordinator, Live-Binärsensor, Kalender und Spieleauswahl verwenden denselben Vertrag. Unbekannte oder unbelegte Absagestatus bleiben unbekannt.
- Letztes Spiel nur bei bestätigtem Abschluss; bewusst fehlende Coordinator-Auswahlen werden im Alle-Spiele-Sensor nicht durch Heuristiken wiederbelebt. Fehler erhalten vorherige Daten/Erfolgszeiten; Diagnosen geben Fehlerklassentypen statt Providerantwort- oder Exceptiontext aus.

### Karten und Aktionen

- Teamkartenrang aus dem tatsächlichen Sensorzustand, enger Legacyfallback auf `attributes.position` nur bei fehlendem State. Keine zusätzliche Turniereinrichtung für die Rangdarstellung nötig.
- Optional `appearance: screenshot` für eine lokal weiße/türkise Teamkarte; Standard bleibt `theme`, andere Karten und das äußere HA-Theme unverändert.
- Drei native Aktionshandler korrekt gebunden: `refresh_team_data`, `diagnose_team`, `reload_config`; Namen, fachlicher Umfang und Cachegrenzen unverändert.

### Prüfung und Aktualisierung

Der Laufzeitstand ist unabhängig reviewt, auf HA2026.12.0 nativ mit echten Flows/Diensten/Neuprozess geprüft und nach gezieltem Liveeinbau technisch sowie durch die kurze Nutzer-Funktionskontrolle abgenommen. Die Versionsanhebung auf `0.2.0` ändert gegenüber diesen abgenommenen Python-/Kartenbytes nur das Manifest. Details und klare Testgrenzen: [Prüfstand](docs/pruefstand.md).

Vor einem Update sichern; bestehenden Einträgen, Logos und Dashboardverweisen keinen Lösch-/Neuaufbau aufzwingen. Regulären Tag `v0.2.0` in der bestehenden benutzerdefinierten Quelle auswählen, nach Installation Home Assistant neu starten und das Frontend neu laden. Original und Fork nicht parallel installieren. Diese Veröffentlichung verändert keine vorhandene HA-Installation selbst.

### Verbleibende Grenzen

Mobile Tabellenbeschneidung und widersprüchlicher Rangslot-/Teamvertrag bleiben offen. Health-`played_matches` bleibt zeitbasiert; die Statistikheuristik kann Zwischenstände als beendet werten. Keine vollständige Absagestatus-, Saisonwechsel-, Marketplace-Migrations- oder Funktionsmatrix zugesagt. Cachezeiten bleiben wirksam; „LIVE“ ist kein Push-/Aktualitätsversprechen. Die vollständige Althistorie folgt unverändert darunter.

## 0.1.0 – 16. November 2026

Erstes reguläres Release des Community-Forks **Areaman51/hass-handball.net**, aufgebaut auf dem MIT-lizenzierten Original von **miggi92** und der PR-88-Historie. Die bisherigen Urheberhinweise bleiben erhalten; Zusammenarbeit ist ausdrücklich willkommen.

### Neu und verbessert

- Zentrale Vereinslogo-Verwaltung im nativen Optionsdialog: Bildadresse, geprüfter Upload und Rückkehr zum API-Original. Gemeinsame persistente Zuordnungen erreichen alle drei Karten unmittelbar; individuelle Kartenausnahmen bleiben möglich.
- Gut erkennbare 64×64-Logos bei „Nächstes Spiel“; kompakte Tabellen-/Spielplan- und Live-Ticker-Logos unverändert.
- Mitgelieferte Team-, Tabellen- und Spielplankarte werden automatisch vom Backend geladen. Benutzerdefinierte Repositoryinstallation ohne Dateikopieren, separates Kartenpaket oder manuelle JS-Ressource.
- Reparierter öffentlicher API-Token-Bootstrap, begrenzter 403-Retry, Fehlerweitergabe und zusätzliche HTML-/URL-/Textdekodierungssicherheit.
- Kumulative HTTP-/Seiten-/Datensatz-/Fan-out- und Cachegrenzen, Erhalt numerischer Identifier und robuste Behandlung fehlender Spieltermine.
- Deskriptorrelativer Uploadpfadschutz, serialisiertes Cleanup bei Abbruch und gehärtete Release-Paketierung mit gepinnten Actions.
- Manifestversion `0.1.0` und Release-Tag `v0.1.0`; kein Python-/Kartencode gegenüber dem vorher live abgenommenen und veröffentlichten Härtungsstand geändert.

### Installation und Grenzen

Home Assistant ab **2026.11.0**, gezielte native Laufzeitprüfung auf **2026.11.1**. Im benutzerdefinierten Repository `v0.1.0` installieren, angeforderten Neustart ausführen und eigene Sportdaten/Dashboardkarten konfigurieren. Vor Aktualisierung oder Quellenwechsel sichern. Bestehende Config-Entries nicht löschen; Original und Fork nicht parallel installieren. Ein bestehender Original→Fork-Quellenwechsel, vollständiger visueller UI-/OAuth-Durchlauf und die ganze Funktions-/Versionsmatrix sind nicht abgenommen. Bekannte Aktionshandler-/Tabellenattribut-/Legacy-Pokalfallback-Grenzen und geerbte Git-Historie bleiben ausdrücklich offengelegt. Details: [Installation](docs/installation-und-umstieg.md), [Prüfstand](docs/pruefstand.md), [Sicherheit](SECURITY.md).

## Historischer Zwischenstand – gezielte Dienstreparatur, seit 0.2.0 enthalten

Die folgenden Angaben dokumentieren den damaligen lokalen Vor-Live-/Vor-Release-Stand; die Reparatur ist inzwischen in0.2.0 enthalten.

- `refresh_team_data`, `diagnose_team` und `reload_config` korrekt an Home Assistant und dessen ServiceCall gebunden; Namen und fachlicher Umfang unverändert.
- Zehn zusätzliche Regressionstestfälle und echte isolierte HA-2026.11.2-Dienstprüfungen einschließlich Wiederanlauf und Erhalt der Eintrags-/Entitätsidentitäten. API-/Cache-/Kartenverhalten nicht verändert.
- Kein neues Release und keine Produktionsinstallation durch diesen lokalen Reparaturstand. Die alte Handlergrenze des oben beschriebenen Releases `v0.1.0` bleibt bis zu einem gezielten Update relevant. Details im [Prüfstand](docs/pruefstand.md#unveröffentlichter-reparaturstand--23-november-2026).

## Historische Härtungsabnahme vom 15./16. November 2026

Lokale Gesamtprüfungen und unabhängige Nachreviews waren abgeschlossen. Die sechs betroffenen Python-Laufzeitdateien wurden anschließend gezielt in einer HA-2026.11.1-Pilotinstallation aktiviert, technisch geprüft und am 16. November vom Pilotnutzer abgenommen. Bei diesem Einbau noch kein vollständiger Quellenwechsel und kein stabiles Release. Der damalige Entwicklungsstand folgt darunter unverändert.

- Legacy-HTTP erhält expliziten Timeout und Redirect-Verbot; Bootstrap-/API-Antworten werden begrenzt gelesen.
- Listen-/Seitenvalidierung, gemeinsame Requestslots und begrenzte Worker verhindern unbegrenzte Pagination und Task-Fan-outs. Kumulative dekomprimierte Bytebudgets, UTF-8-Feldgrenzen und größenbegrenzte Caches ergänzen die Einzelantwortlimits; Turnierarbeitsgrenzen greifen auch vor weiteren Unterabfragen und bei Cachetreffern. Grenzverletzungen sind Fehler statt erfolgreicher Teilergebnisse.
- Erlaubte fehlende Spieltermine lösen weder in der Live-Erkennung noch beim Turniersortieren einen Updatefehler aus.
- Logo-Uploads prüfen Pfadkomponenten und Hashziele deskriptorrelativ ohne Symlink-Fallback; bestehende Grafiken werden nicht überschrieben oder gelöscht. Bei Upload-Abbruch bleibt die Serialisierung bis zum tatsächlichen Executor-/Upload-Cleanup erhalten.
- Release-Tag über explizite Umgebungsvariable und validierten stdlib-Pakethelfer verarbeiten, Manifest als JSON ändern. Actionversionen auf überprüfte Commit-IDs pinnen und Checkout-Zugangsdaten nicht persistieren.
- Konkrete Grenzen, Kompatibilität und Prüfungen: [Lokale Härtung](docs/sicherheit-haertung.md). Keine behauptete Bereinigung der geerbten Git-Historie und kein vollständiger Produktionsaudit.
- Automatische Installation als benutzerdefiniertes Repository ist der empfohlene Bezugsweg; kein Katalogantrag und kein separates Kartenpaket erforderlich. [Installationsanleitung](README.md#empfohlen-benutzerdefiniertes-repository--ohne-dateikopieren). Kontrollierter Wechsel einer bestehenden Originalquelle bleibt eine getrennte, ungetestete Migration.
- Distributionsmetadaten: den überflüssigen `aiohttp`-Eintrag aus den Manifest-Requirements entfernt; Home Assistant bringt dieses Paket bereits selbst mit und hassfest lehnt dessen doppelte Deklaration ab. Kein Python-/Kartencode geändert. Drei zusätzliche Metadatenregressionen sichern die Quelle ohne Release-Asset und die drei mitgelieferten Karten ab.

## 0.0.32.dev0 – Community-Entwicklungsstand auf main, noch kein Fork-Release

Dieser Abschnitt beschreibt den zusammengeführten Entwicklungsstand des Forks **Areaman51/hass-handball.net**, kein veröffentlichtes Release und keine vollständige Releaseabnahme. Die folgenden älteren Abschnitte bleiben als ursprüngliche Änderungshistorie erhalten. Insbesondere ist die historische Löschanweisung unter v0.0.29 **nicht** die aktuelle Anleitung zum Fork-Wechsel: bestehende HA-Konfigurationseinträge erhalten; siehe [Installation und Rollback](docs/installation-und-umstieg.md).

### Übernommene Weiterentwicklung aus der PR-88-Historie

- Neuer-API-Referer, verbesserte Erkennung kommender Heim-/Auswärtsspiele und tatsächlich zukünftige `upcoming_matches`.
- Gesundheitsauswertung ohne pauschale Veraltung mangels API-Zeitstempel, Laufzeitmessungen und Eintragsdiagnose.
- Geräteverknüpfungen, verbesserte Turnierzuordnung und Sammlung der Turnierspiele über Teamspielpläne.
- Turnier-Spielplan-Sensor mit kommenden Begegnungen, bis zu 21 jüngsten Begegnungen und Gruppierung nach Spieltag beziehungsweise Kalenderwoche.
- Mitgelieferte Spielplankarte sowie Team-/Tabellenkarten mit gezielteren DOM-Aktualisierungen und Cache-Busting für Frontenddateien.

### Zentrale Logo-Verwaltung

- Nativer Optionsdialog mit Mannschaftsauswahl über alle eingerichteten Einträge, Bildadresse, geprüftem PNG-/JPEG-/WebP-Upload und bestätigter Rückkehr zum API-Original.
- Dauerhafte gemeinsame Zuordnung und sofortige Verteilung an Team-, Tabellen- und Spielplankarte, ohne externe Abfrage oder Core-Neustart bei Logoänderungen. Individuelle Karten-Ausnahmen behalten Vorrang.
- Inhaltsprüfung, Größenbegrenzung, metadatenfreie PNG-Neukodierung, atomare unveränderliche Hashdateien und enger eigener Auslieferungspfad. Kein serverseitiger Download beliebiger Bildadressen.
- Intervalloptionen und API-Originalbilder bleiben erhalten. Beschädigter optionaler Logo-Store blockiert die übrigen Handballdaten nicht; fehlerhafte Daten werden nicht still überschrieben. [Anleitung und öffentlich erreichbare Bildadressen](docs/vereinslogos.md).
- Sensorabonnements überleben anfänglich fehlgeschlagenes Store-Laden; nach Reparatur erreichen spätere Logoänderungen bereits vorhandene Sensoren sofort. Cleanup und Veröffentlichung erst nach erfolgreicher Speicherung sind regressionsgeprüft.
- Größere Logos in „Nächstes Spiel“: 64×64 statt 36×36 Pixel bei erhaltenem Seitenverhältnis. Live-Ticker, Tabelle und Spielplan behalten ihre bisherigen Logogrößen.

### Optionale Logoquellen

- Alle drei Dashboard-Karten unterstützen `logo_overrides`: optionale Bildadressen je Mannschaftsname, unabhängig von bestimmten Vereinen oder Wettbewerben.
- Namensabgleich vereinheitlicht Groß-/Kleinschreibung und Leerzeichen. Ohne passende gültige Zuordnung bleibt das API-Bild erhalten; fehlschlagende Ersatzbilder fallen auf das API-Bild und gegebenenfalls einen neutralen leeren Bildplatz zurück.
- Sichere URL-Auswahl und HTML-Escaping bleiben erhalten; die Spielplankarte kann Ersatzlogos auch ohne Tabellenentität zeigen.
- Keine automatische Bildersuche, keine pauschale Hintergrundentfernung und keine mitgelieferten fremden Vereinsgrafiken. Die Funktion repariert keine bereits verlorenen Bildteile; dafür ist eine bessere Bildquelle nötig.

### API-Reparaturen im November 2026

- Öffentlichen `client-token` automatisch aus der Webseite laden, pro HA-Instanz zwischenspeichern und parallele Bootstrap-Abfragen koordinieren.
- User-Agent auf die eigenen handball.net-Anfragen begrenzen; API-Referer bleibt am API-Origin ausgerichtet.
- Nach 403 einmalig Token erneuern und erneut abfragen; HTTP-, Verbindungs-, JSON- und explizite API-Fehler als Fehler weitergeben statt als erfolgreiche leere Daten zu behandeln.
- Bekannte Tokenwerte aus begrenzten Fehlerausschnitten entfernen und gescheiterte Antworten nicht als gültige API-Daten cachen.
- Wesentliche Spielplan-/Turnierfehler an den Coordinator weiterreichen, statt vorherige Daten still durch leere Erfolgsmeldungen zu ersetzen; optionale Daten bleiben teilweise Best Effort.

### Sicherheits- und Robustheitskorrekturen

- Zusätzliche Absicherung der Team-/Tabellenkarten gegen HTML-/Script-Injektion aus angezeigten Werten und URLs.
- Ungültige Textdekodierung im HTTP-Pfad als kontrollierten Abruffehler behandeln.
- Ergänzende Python- und Node-Regressionstests für diese Fehlerklassen.
- Laufzeit-, Authentifizierungs-, Datenbank- und Bytecodedateien aus dem aktuellen Sourcebaum entfernen und gegen erneutes Hinzufügen ignorieren. **Die ursprüngliche Git-Historie bleibt erhalten; historische Inhalte sind dadurch nicht aus alten Commits oder Kopien gelöscht.** Siehe [SECURITY.md](SECURITY.md).

Der öffentliche GitHub-Stand enthält damit zusätzliche Sicherheits-/Robustheitskorrekturen gegenüber dem als Ausgangspunkt geprüften Laufzeitstand. Er ist **nicht vollständig bytegleich mit einer unverändert weiterlaufenden HA-Installation**. Eine Sourceprüfung ist kein Nachweis einer ausgerollten Aktualisierung.

### Dokumentation und Installationsstand

- Deutsche Hauptanleitung, englische Kurzfassung, vollständige Konfigurations-/Entitäten-/Kartenreferenzen und Beitragsdokumentation.
- Vollständiges Backup, Erhalt bestehender Config-Entries, keine parallele Installation von Original und Fork sowie vorsichtiger Rollback beschrieben.
- Entwicklungsversion auf `main` mit `zip_release: false`, ohne vorausgesetztes Release-Asset. HACS nur als benutzerdefinierte Quelle und Branch-Auswahl nur, wenn die installierte HACS-Version sie unterstützt; **HACS-Umstieg weiterhin nicht real getestet**.

### Prüfstand und offene Grenzen

- Python-Regressionssuite mit HA-Stubs und ergänzende Node-Tests werden lokal ausgeführt; keine pauschale abschließende Testzahl für jeden späteren Entwicklungscommit.
- Ein echter API-Smoke gegen ausgewählte Datenpfade war erfolgreich. Das ist weder eine echte HA-Integrationssuite noch eine vollständige Funktions-/Releaseabnahme.
- Zentraler Logo-Einbau und größere Teamlogos wurden zusätzlich gezielt unter HA 2026.11.1 in einer Pilotinstallation mit bestehenden Einträgen abgenommen: native URL-/Upload-/Reset-Optionen, unmittelbare Sensorupdates und sechs Browserfälle mit live ausgelieferten Karten. Das ersetzt keinen vollständigen Marketplace-/HACS-Umstiegstest oder eine vollständige angemeldete HA-/Companion-App-Abnahme.
- Vorhandene GitHub-Workflows bleiben unverändert und führen pytest/Node derzeit nicht aus. HACS-/hassfest-Validierung ist kein Ersatz für diese Tests.
- Reale HA-UI-/Options-/Service-/Kalender-/Browser- und HACS-Migrationsprüfungen sind gesondert erforderlich. Bekannte Attribut- und Handlerabweichungen sind in [Dashboard-Karten](docs/dashboard-karten.md), [Fehlersuche](docs/fehlersuche.md) und [Entwicklung](docs/entwicklung.md) offengelegt.

## v0.0.31

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.30...v0.0.31)

### 🚀 Enhancements

- Migrate live ticker to the new handball.net API ([b4fdc6b](https://github.com/miggi92/hass-handball.net/commit/b4fdc6b))

### 🏡 Chore

- **release:** V0.0.30 ([19efc23](https://github.com/miggi92/hass-handball.net/commit/19efc23))

### ❤️ Contributors

- Claude <noreply@anthropic.com>
- Miguel ([@miggi92](https://github.com/miggi92))

## v0.0.30

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.29...v0.0.30)

### 🚀 Enhancements

- Show league in team picker, fix stale devices on club reconfigure ([7ec002d](https://github.com/miggi92/hass-handball.net/commit/7ec002d))
- Add search-based tournament setup, drop dead manual entry ([b317dd8](https://github.com/miggi92/hass-handball.net/commit/b317dd8))

### 🩹 Fixes

- Clean up dead code and stale club device on club switch ([2bf6d20](https://github.com/miggi92/hass-handball.net/commit/2bf6d20))

### 📖 Documentation

- Note breaking ID change in v0.0.29 changelog ([d8afcfa](https://github.com/miggi92/hass-handball.net/commit/d8afcfa))

### 🏡 Chore

- **release:** V0.0.29 ([0982dd0](https://github.com/miggi92/hass-handball.net/commit/0982dd0))
- 🔖  updated version ([44cee72](https://github.com/miggi92/hass-handball.net/commit/44cee72))

### ❤️ Contributors

- Claude <noreply@anthropic.com>
- Miguel ([@miggi92](https://github.com/miggi92))

## v0.0.29

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.28...v0.0.29)

### ⚠️ Breaking Changes

handball.net retired its old API and switched to a new one, which also assigned new IDs to every club and team. **All previously configured teams, clubs and tournaments will stop working** after this update.

To fix it: remove your existing Handball.net integration entries in Home Assistant and set them up again (Settings → Devices & Services → Handball.net → ⋮ → Delete, then re-add). This is unfortunately unavoidable, since the old IDs no longer exist on handball.net's side.

### 🚀 Enhancements

- Migrate club/team lookup to the new handball.net API ([9df0910](https://github.com/miggi92/hass-handball.net/commit/9df0910))
- Migrate team schedule lookup to the new handball.net API ([a984536](https://github.com/miggi92/hass-handball.net/commit/a984536))
- Migrate team info and league table to the new handball.net API ([6e52246](https://github.com/miggi92/hass-handball.net/commit/6e52246))

### 🩹 Fixes

- Use bare handball.net origin as referer for club search ([bdb1d86](https://github.com/miggi92/hass-handball.net/commit/bdb1d86))

### 🏡 Chore

- Relicense under MIT ([855476f](https://github.com/miggi92/hass-handball.net/commit/855476f))
- Relicense under MIT ([8a28b89](https://github.com/miggi92/hass-handball.net/commit/8a28b89))

### ❤️ Contributors

- Claude <noreply@anthropic.com>

## v0.0.28

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.27...v0.0.28)

### 🩹 Fixes

- 🐛  fixed not every game showing in cal ([41ce432](https://github.com/miggi92/hass-handball.net/commit/41ce432))

### ❤️ Contributors

- Miguel

## v0.0.27

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.26...v0.0.27)

### 🚀 Enhancements

- ✨  added remaining teams sensor for k.o. tournaments ([b2c2e42](https://github.com/miggi92/hass-handball.net/commit/b2c2e42))
- ✨  only show remaining teams sensor for tournaments without table ([ae01f0f](https://github.com/miggi92/hass-handball.net/commit/ae01f0f))
- ✨  added performance to health sensor ([2d63945](https://github.com/miggi92/hass-handball.net/commit/2d63945))

### 🔥 Performance

- ⚡️  improved performance ([73724ea](https://github.com/miggi92/hass-handball.net/commit/73724ea))
- ⚡️  improved cal performance ([4337908](https://github.com/miggi92/hass-handball.net/commit/4337908))

### 🩹 Fixes

- Declare http dependency for hassfest validation ([d162d46](https://github.com/miggi92/hass-handball.net/commit/d162d46))
- 🐛  table only showing 10 entries ([59f5cc7](https://github.com/miggi92/hass-handball.net/commit/59f5cc7))

### 🏡 Chore

- 🔖  update version ([5691b20](https://github.com/miggi92/hass-handball.net/commit/5691b20))

### ❤️ Contributors

- Miguel

## v0.0.26

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.25...v0.0.26)

### 🩹 Fixes

- 🐛  fix for tournament without table ([e175366](https://github.com/miggi92/hass-handball.net/commit/e175366))

### 🏡 Chore

- Upgrade version ([c22b163](https://github.com/miggi92/hass-handball.net/commit/c22b163))

### ❤️ Contributors

- Miguel

## v0.0.25

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.24...v0.0.25)

### 🚀 Enhancements

- ✨  updated lovelace cards ([0235120](https://github.com/miggi92/hass-handball.net/commit/0235120))

### 🩹 Fixes

- 🐛  fixed error in flow ([9ebe899](https://github.com/miggi92/hass-handball.net/commit/9ebe899))

### 🏡 Chore

- 🔖  update version ([3ab879d](https://github.com/miggi92/hass-handball.net/commit/3ab879d))

### ❤️ Contributors

- Miguel

## v0.0.24

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.23...v0.0.24)

### 🩹 Fixes

- 🐛  fixed loading issues ([a40cf74](https://github.com/miggi92/hass-handball.net/commit/a40cf74))

### ❤️ Contributors

- Miguel

## v0.0.23

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.22...v0.0.23)

### 🚀 Enhancements

- ✨  changed logo entities ([e4c94a7](https://github.com/miggi92/hass-handball.net/commit/e4c94a7))
- ✨  added lovelace cards ([6117f18](https://github.com/miggi92/hass-handball.net/commit/6117f18))

### 🩹 Fixes

- 🐛  fixed error ([78804fe](https://github.com/miggi92/hass-handball.net/commit/78804fe))

### 🏡 Chore

- 🔖  updated version ([2f15119](https://github.com/miggi92/hass-handball.net/commit/2f15119))

### ❤️ Contributors

- Miguel

## v0.0.22

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.21...v0.0.22)

### 🚀 Enhancements

- ✨  central koordinator ([f450e28](https://github.com/miggi92/hass-handball.net/commit/f450e28))

### 🩹 Fixes

- 🐛  fixed warning in log when changing teams ([8a83c3e](https://github.com/miggi92/hass-handball.net/commit/8a83c3e))
- 🐛  fixed tests ([b424fb2](https://github.com/miggi92/hass-handball.net/commit/b424fb2))

### 💅 Refactors

- ♻️  optimize code ([de3f8b7](https://github.com/miggi92/hass-handball.net/commit/de3f8b7))

### 🏡 Chore

- 🔖  updated version ([d68b418](https://github.com/miggi92/hass-handball.net/commit/d68b418))

### ✅ Tests

- 🧪  fixed tests ([a53c086](https://github.com/miggi92/hass-handball.net/commit/a53c086))

### ❤️ Contributors

- Miguel

## v0.0.21

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.20...v0.0.21)

### 🚀 Enhancements

- ✨  added logo on club level ([031586c](https://github.com/miggi92/hass-handball.net/commit/031586c))
- ✨  added frontend card ([929204b](https://github.com/miggi92/hass-handball.net/commit/929204b))

### 🩹 Fixes

- 🐛  old teams couldn't be removed ([54a95a8](https://github.com/miggi92/hass-handball.net/commit/54a95a8))

### 🏡 Chore

- Update version ([c4d49e5](https://github.com/miggi92/hass-handball.net/commit/c4d49e5))
- ⬆️  update pnpm ([4568d3a](https://github.com/miggi92/hass-handball.net/commit/4568d3a))

### ❤️ Contributors

- Miguel

## v0.0.20

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.19...v0.0.20)

### 🚀 Enhancements

- ✨  init ha container ([1629d13](https://github.com/miggi92/hass-handball.net/commit/1629d13))

### 🩹 Fixes

- 🐛  fixed config flow error ([e7124da](https://github.com/miggi92/hass-handball.net/commit/e7124da))
- 🐛  fixed naming ([67f1582](https://github.com/miggi92/hass-handball.net/commit/67f1582))
- 🐛  fixed error ([e7208ac](https://github.com/miggi92/hass-handball.net/commit/e7208ac))
- 🐛  fixed naming ([d0c5c4d](https://github.com/miggi92/hass-handball.net/commit/d0c5c4d))
- 🐛  fixed dropdown ([3a17a9d](https://github.com/miggi92/hass-handball.net/commit/3a17a9d))

### 💅 Refactors

- ♻️  changed naming ([b6cee79](https://github.com/miggi92/hass-handball.net/commit/b6cee79))

### 🏡 Chore

- ⬆️  upgrade deps ([647bea0](https://github.com/miggi92/hass-handball.net/commit/647bea0))
- 🙈  ignore some home assistant files ([551a09c](https://github.com/miggi92/hass-handball.net/commit/551a09c))
- 🙈  ignore folders ([31437b6](https://github.com/miggi92/hass-handball.net/commit/31437b6))

### ❤️ Contributors

- Miguel

## v0.0.19

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.18...v0.0.19)

### 🚀 Enhancements

- ✨  changed id handling ([9867b74](https://github.com/miggi92/hass-handball.net/commit/9867b74))

### 🩹 Fixes

- 🐛  fixed league ids not showing ([12cfd13](https://github.com/miggi92/hass-handball.net/commit/12cfd13))

### 💅 Refactors

- ♻️  optimize code ([16ebaf2](https://github.com/miggi92/hass-handball.net/commit/16ebaf2))

### 🏡 Chore

- Updated version ([30bfded](https://github.com/miggi92/hass-handball.net/commit/30bfded))
- ⬆️  upgrade version ([9511220](https://github.com/miggi92/hass-handball.net/commit/9511220))

### ❤️ Contributors

- Miguel

## v0.0.18

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.17...v0.0.18)

### 🚀 Enhancements

- ✨  updated reconfig flow ([8797460](https://github.com/miggi92/hass-handball.net/commit/8797460))

### 🩹 Fixes

- 🐛  fixed naming ([b61d15e](https://github.com/miggi92/hass-handball.net/commit/b61d15e))

### 💅 Refactors

- ♻️  refactor code ([fcbd406](https://github.com/miggi92/hass-handball.net/commit/fcbd406))

### ❤️ Contributors

- Miguel

## v0.0.17

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.16...v0.0.17)

### 🚀 Enhancements

- ✨  changed device name ([a7cfe58](https://github.com/miggi92/hass-handball.net/commit/a7cfe58))

### 🏡 Chore

- **release:** V0.0.16 ([2f32985](https://github.com/miggi92/hass-handball.net/commit/2f32985))

### ❤️ Contributors

- Miguel

## v0.0.16

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.15...v0.0.16)

### 🚀 Enhancements

- ✨  group teams under a club entry ([77e9a3f](https://github.com/miggi92/hass-handball.net/commit/77e9a3f))
- ✨  reconfig team id ([970545e](https://github.com/miggi92/hass-handball.net/commit/970545e))

### 🩹 Fixes

- 🐛  fixed version number on manifest ([82b44e3](https://github.com/miggi92/hass-handball.net/commit/82b44e3))

### 🏡 Chore

- **release:** V0.0.15 ([87fb4de](https://github.com/miggi92/hass-handball.net/commit/87fb4de))
- 🔖  updated version ([906b605](https://github.com/miggi92/hass-handball.net/commit/906b605))

### ❤️ Contributors

- Miguel ([@miggi92](https://github.com/miggi92))

## v0.0.15

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.14...v0.0.15)

### 🚀 Enhancements

- ✨  added tournament to club teams ([8cc17a8](https://github.com/miggi92/hass-handball.net/commit/8cc17a8))

### 🩹 Fixes

- 🐛  fixed version numbers ([5b7685e](https://github.com/miggi92/hass-handball.net/commit/5b7685e))

### 🏡 Chore

- **release:** V0.0.12 ([a133fc5](https://github.com/miggi92/hass-handball.net/commit/a133fc5))

### ❤️ Contributors

- Miguel ([@miggi92](https://github.com/miggi92))

## v0.0.12

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.14...v0.0.12)

### 🚀 Enhancements

- ✨  added tournament to club teams ([8cc17a8](https://github.com/miggi92/hass-handball.net/commit/8cc17a8))

### ❤️ Contributors

- Miguel ([@miggi92](https://github.com/miggi92))

## v0.0.11

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.10...v0.0.11)

### 🩹 Fixes

- 🐛  fixed state showing json instead of name ([da9716c](https://github.com/miggi92/hass-handball.net/commit/da9716c))
- 🐛  fixed next game sensor shows json in state ([2001625](https://github.com/miggi92/hass-handball.net/commit/2001625))

### 🏡 Chore

- **release:** V0.0.10 ([9b335e4](https://github.com/miggi92/hass-handball.net/commit/9b335e4))

### ❤️ Contributors

- Miguel ([@miggi92](https://github.com/miggi92))

## v0.0.10

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.9...v0.0.10)

### 🩹 Fixes

- 🐛  fixed utils not working ([117b447](https://github.com/miggi92/hass-handball.net/commit/117b447))

### 🏡 Chore

- **release:** V0.0.9 ([d60096f](https://github.com/miggi92/hass-handball.net/commit/d60096f))

### ❤️ Contributors

- Miguel ([@miggi92](https://github.com/miggi92))

## v0.0.9

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.8...v0.0.9)

### 🚀 Enhancements

- ✨  added more team information for next match attribute ([4fd8b5d](https://github.com/miggi92/hass-handball.net/commit/4fd8b5d))

### 💅 Refactors

- ♻️  changed logo ([8e83c33](https://github.com/miggi92/hass-handball.net/commit/8e83c33))
- ♻️  moved utils to seperate files ([54c4b21](https://github.com/miggi92/hass-handball.net/commit/54c4b21))
- ♻️  calling new utils class ([34fd2e8](https://github.com/miggi92/hass-handball.net/commit/34fd2e8))

### 📖 Documentation

- 📝  changed lovelace next game with current changes ([0f4abe7](https://github.com/miggi92/hass-handball.net/commit/0f4abe7))

### 🏡 Chore

- **release:** V0.0.8 ([e8b0a11](https://github.com/miggi92/hass-handball.net/commit/e8b0a11))
- ➕  added conventional commits to devcontainer extensions ([2d5e850](https://github.com/miggi92/hass-handball.net/commit/2d5e850))

### ❤️ Contributors

- Miguel ([@miggi92](https://github.com/miggi92))

## v0.0.8

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.7...v0.0.8)

### 🚀 Enhancements

- ✨  added team card with next matches ([672db10](https://github.com/miggi92/hass-handball.net/commit/672db10))
- ✨  normalize logo url ([7f4a009](https://github.com/miggi92/hass-handball.net/commit/7f4a009))

### 📖 Documentation

- 📝  added lovelace card for tournament ([3cb3772](https://github.com/miggi92/hass-handball.net/commit/3cb3772))

### 🏡 Chore

- 🔧  added devcontainer json ([78d32f6](https://github.com/miggi92/hass-handball.net/commit/78d32f6))
- ✏️  changed '..' to '.' ([705a05d](https://github.com/miggi92/hass-handball.net/commit/705a05d))
- Added setup script for dev container ([dd126ef](https://github.com/miggi92/hass-handball.net/commit/dd126ef))
- Added scripts from blueprint ([0b4c81a](https://github.com/miggi92/hass-handball.net/commit/0b4c81a))
- Updated files added config ([67eb619](https://github.com/miggi92/hass-handball.net/commit/67eb619))
- Upgrade devcontainer with corepack ([e8e222b](https://github.com/miggi92/hass-handball.net/commit/e8e222b))

### ✅ Tests

- 🧪  init pytest ([f879cf6](https://github.com/miggi92/hass-handball.net/commit/f879cf6))

### ❤️ Contributors

- Miguel ([@miggi92](https://github.com/miggi92))
- Miggi92 ([@miggi92](https://github.com/miggi92))

## v0.0.7

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.6...v0.0.7)

### 🩹 Fixes

- ✏️  fixed typo ([5d0cfb2](https://github.com/miggi92/hass-handball.net/commit/5d0cfb2))

### 📖 Documentation

- 📝  added open in hacs button ([644dc73](https://github.com/miggi92/hass-handball.net/commit/644dc73))
- 📝  added download badge ([8b1a2f6](https://github.com/miggi92/hass-handball.net/commit/8b1a2f6))

### 🏡 Chore

- 🔧  added release zips ([e5e95fc](https://github.com/miggi92/hass-handball.net/commit/e5e95fc))
- 🔧  added quality scale ([d2cbded](https://github.com/miggi92/hass-handball.net/commit/d2cbded))
- 🔧  changed quality scale to custom ([6c719a6](https://github.com/miggi92/hass-handball.net/commit/6c719a6))

### ❤️ Contributors

- Miguel ([@miggi92](https://github.com/miggi92))

## v0.0.6

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.5...v0.0.6)

### 🚀 Enhancements

- ✨  move team name to state ([edfe9b7](https://github.com/miggi92/hass-handball.net/commit/edfe9b7))
- ✨  changed release naming logic ([cd222c4](https://github.com/miggi92/hass-handball.net/commit/cd222c4))
- ✨  reduced size ([efdb160](https://github.com/miggi92/hass-handball.net/commit/efdb160))
- ✨  added tournament sensors ([b5d404e](https://github.com/miggi92/hass-handball.net/commit/b5d404e))
- ✨  added base sensors ([868135c](https://github.com/miggi92/hass-handball.net/commit/868135c))
- ✨  added tournament calendar ([a264e46](https://github.com/miggi92/hass-handball.net/commit/a264e46))

### 🩹 Fixes

- 🐛  fixed duplicate events in calendar ([54dd95a](https://github.com/miggi92/hass-handball.net/commit/54dd95a))
- 🐛  fixed logos not showing ([e5caea9](https://github.com/miggi92/hass-handball.net/commit/e5caea9))
- 🐛  fixed stats ([4e05ead](https://github.com/miggi92/hass-handball.net/commit/4e05ead))
- 🐛  fixed deprecation warning ([86ff437](https://github.com/miggi92/hass-handball.net/commit/86ff437))
- 🐛  fixed error ([477c22e](https://github.com/miggi92/hass-handball.net/commit/477c22e))
- 🐛  fixed error ([e664c11](https://github.com/miggi92/hass-handball.net/commit/e664c11))
- 🐛  fixed home assistant errors ([43bb2a2](https://github.com/miggi92/hass-handball.net/commit/43bb2a2))
- 🐛  fix errors ([b928eb6](https://github.com/miggi92/hass-handball.net/commit/b928eb6))
- 🐛  fixed import ([e467ab5](https://github.com/miggi92/hass-handball.net/commit/e467ab5))
- 🐛  fixed home assistant errors ([43bb2a2](https://github.com/miggi92/hass-handball.net/commit/43bb2a2))
- 🐛  fixed error ([b69d271](https://github.com/miggi92/hass-handball.net/commit/b69d271))
- 🐛  fixed team id error ([ac3ef29](https://github.com/miggi92/hass-handball.net/commit/ac3ef29))
- 🐛  fixed config error# ([86fa195](https://github.com/miggi92/hass-handball.net/commit/86fa195))

### 💅 Refactors

- 🔥  removed "liga" from device names ([e60b628](https://github.com/miggi92/hass-handball.net/commit/e60b628))
- ♻️  removed comment ([737a04c](https://github.com/miggi92/hass-handball.net/commit/737a04c))
- ♻️  refactor file structure ([235cc2d](https://github.com/miggi92/hass-handball.net/commit/235cc2d))

### 📖 Documentation

- 📝  updated changelog ([fd21232](https://github.com/miggi92/hass-handball.net/commit/fd21232))

### ❤️ Contributors

- Miguel ([@miggi92](https://github.com/miggi92))
- Renovate Bot ([@renovatebot](https://github.com/renovatebot))

## v0.0.5

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.4...v0.0.5)

### 🩹 Fixes

- 🐛  Fixed naming ([de27817](https://github.com/miggi92/hass-handball.net/commit/de27817))

### ❤️ Contributors

- Miguel ([@miggi92](https://github.com/miggi92))

## v0.0.4

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.3...v0.0.4)

### 🚀 Enhancements

- ✨  changed entity names ([36fb042](https://github.com/miggi92/hass-handball.net/commit/36fb042))
- ✨  added icon ([61ace9d](https://github.com/miggi92/hass-handball.net/commit/61ace9d))
- ✨  update entity names ([e2f8ae1](https://github.com/miggi92/hass-handball.net/commit/e2f8ae1))
- 🔥  show picture only on all games sensor ([2d81ab9](https://github.com/miggi92/hass-handball.net/commit/2d81ab9))
- ✨  changed games sensors ([c7e80a3](https://github.com/miggi92/hass-handball.net/commit/c7e80a3))
- ✨  added statistics ([9c6e377](https://github.com/miggi92/hass-handball.net/commit/9c6e377))
- ✨  added formatted timestamps ([26d49ac](https://github.com/miggi92/hass-handball.net/commit/26d49ac))
- ✨  added team logo ([7ad1cf2](https://github.com/miggi92/hass-handball.net/commit/7ad1cf2))
- ✨  validate team id ([ae3e522](https://github.com/miggi92/hass-handball.net/commit/ae3e522))
- ✨  added health sensor ([4abbe6d](https://github.com/miggi92/hass-handball.net/commit/4abbe6d))

### 🩹 Fixes

- 🐛  fixed sensor not working ([9bd6fd8](https://github.com/miggi92/hass-handball.net/commit/9bd6fd8))
- 🐛  liveticker not starting at game start ([869968e](https://github.com/miggi92/hass-handball.net/commit/869968e))

### 💅 Refactors

- ♻️  refactor code ([e5664fa](https://github.com/miggi92/hass-handball.net/commit/e5664fa))

### 📖 Documentation

- 📝  resized pictures ([d4ec9fe](https://github.com/miggi92/hass-handball.net/commit/d4ec9fe))

### 🏡 Chore

- 🍱  updated integration example picture ([cadea3e](https://github.com/miggi92/hass-handball.net/commit/cadea3e))
- 🌐  updated translations ([c452271](https://github.com/miggi92/hass-handball.net/commit/c452271))

### ❤️ Contributors

- Miguel ([@miggi92](https://github.com/miggi92))


## v0.0.3

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.2...v0.0.3)

### 🚀 Enhancements

- ✨  handle live games ([d20bced](https://github.com/miggi92/hass-handball.net/commit/d20bced))
- ✨  read liveticker events ([e199615](https://github.com/miggi92/hass-handball.net/commit/e199615))
- ✨  show teamname ([1d942c7](https://github.com/miggi92/hass-handball.net/commit/1d942c7))
- ✨  added table ranking sensor ([6048a63](https://github.com/miggi92/hass-handball.net/commit/6048a63))

### 🩹 Fixes

- 🐛  fixed wrong date format ([b162404](https://github.com/miggi92/hass-handball.net/commit/b162404))
- 🐛  fixed table place not showing ([395c90d](https://github.com/miggi92/hass-handball.net/commit/395c90d))
- 🐛  fixed errors ([24465c7](https://github.com/miggi92/hass-handball.net/commit/24465c7))
- 🐛  fixed home assistant deprecation warning ([e53aea9](https://github.com/miggi92/hass-handball.net/commit/e53aea9))

### 💅 Refactors

- ♻️  added own api file ([67f17b5](https://github.com/miggi92/hass-handball.net/commit/67f17b5))
- ♻️  reduced attribute size ([bafc64d](https://github.com/miggi92/hass-handball.net/commit/bafc64d))
- ♻️  split sensors in seperate files ([f8f5622](https://github.com/miggi92/hass-handball.net/commit/f8f5622))

### 📖 Documentation

- 📝  changed picture size ([9f92ae8](https://github.com/miggi92/hass-handball.net/commit/9f92ae8))

### 🏡 Chore

- 📝  changed name ([8287867](https://github.com/miggi92/hass-handball.net/commit/8287867))
- 📝  changed model name ([c9cdd6a](https://github.com/miggi92/hass-handball.net/commit/c9cdd6a))

### ❤️ Contributors

- Miguel ([@miggi92](https://github.com/miggi92))


## v0.0.2

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.1...v0.0.2)

### 🚀 Enhancements

- ✨  added reconfiguration ([e36b754](https://github.com/miggi92/hass-handball.net/commit/e36b754))
- ✨  added binary sensor ([fd72def](https://github.com/miggi92/hass-handball.net/commit/fd72def))
- ✨  added live update interval ([9cde757](https://github.com/miggi92/hass-handball.net/commit/9cde757))
- ✨  added liveticker active sensor ([d615cbd](https://github.com/miggi92/hass-handball.net/commit/d615cbd))
- ✨  added update intervall to config ([07b8341](https://github.com/miggi92/hass-handball.net/commit/07b8341))
- ✨  added options flow ([d99c468](https://github.com/miggi92/hass-handball.net/commit/d99c468))


### 📖 Documentation

- 💸  added sponsors to readme ([c0b0416](https://github.com/miggi92/hass-handball.net/commit/c0b0416))
- 📝  added example pictures and configuration and features ([82c612f](https://github.com/miggi92/hass-handball.net/commit/82c612f))
- 📝  updated url path ([70ec55f](https://github.com/miggi92/hass-handball.net/commit/70ec55f))

### 🩹 Fixes

- 🐛  fixed hassfest validation error ([aadccb8](https://github.com/miggi92/hass-handball.net/commit/aadccb8))
- 🐛  fixed unique id missing ([4f20fe1](https://github.com/miggi92/hass-handball.net/commit/4f20fe1))
- 🐛  fixed errors ([18cf921](https://github.com/miggi92/hass-handball.net/commit/18cf921))
- 🐛  fixed deprecation warning ([60056b5](https://github.com/miggi92/hass-handball.net/commit/60056b5))
- 🐛  fixed grouping ([1cf57a6](https://github.com/miggi92/hass-handball.net/commit/1cf57a6))
- 🐛  fixed config not showing ([1639f71](https://github.com/miggi92/hass-handball.net/commit/1639f71))
- 🐛  fixed sensor not showing ([3ebd26e](https://github.com/miggi92/hass-handball.net/commit/3ebd26e))
- 🐛  fixed can't config polling intervall afterwards ([5a93721](https://github.com/miggi92/hass-handball.net/commit/5a93721))

### 🏡 Chore

- 🔥  removed binary_sensor ([351c9af](https://github.com/miggi92/hass-handball.net/commit/351c9af))
- Added license ([c5b7b3e](https://github.com/miggi92/hass-handball.net/commit/c5b7b3e))

### ❤️ Contributors

- Miguel ([@miggi92](https://github.com/miggi92))

## v0.0.1

[compare changes](https://github.com/miggi92/hass-handball.net/compare/v0.0.1-beta.9...v0.0.1)

### 🚀 Enhancements

- init project
- added calendar entity
- added sensor entity for all games
- added sensor entity for home games
- added sensor entity for away games

### 🏡 Chore

- 🔧  added package.json ([5f0e2d1](https://github.com/miggi92/hass-handball.net/commit/5f0e2d1))
- Added version number ([de67ee2](https://github.com/miggi92/hass-handball.net/commit/de67ee2))

### ❤️ Contributors

- Miguel ([@miggi92](https://github.com/miggi92))

