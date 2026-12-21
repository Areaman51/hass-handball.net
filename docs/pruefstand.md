# Prüfstand – Version0.2.1 und historische Releases

## Release0.2.1 – 21. Dezember 2026

Version0.2.1 bündelt die nachfolgend dokumentierte, unabhängig reviewte und technisch sowie nutzerseitig live abgenommene Wartung. Gegenüber den abgenommenen Python-/Kartenbytes unterscheidet sich der Laufzeitumfang nur in `manifest.json`: Version0.2.1. Keine neue Abhängigkeit, kein veränderter Workflow, keine ID-/Options-/Logo-/Dashboardmigration.

Der exakte Releaseexport wird mit der bestehenden Python-/Node-Suite, drei JS-Syntaxprüfungen, relativen Dokumentationslinks/YAML-Beispielen und dem unveränderten Release-Pakethelfer geprüft. Native Funktionsprüfung unter HA2026.12.3 einschließlich Wiederanlauf im neuen Prozess wird gegen genau diesen versionierten Export ausgeführt; die nachfolgend beschriebenen55Prüfungen je Prozess sind keine bloßen Modulimports. Lokale Releaseprüfung, tatsächliche GitHub-CI und öffentliche Paket-/Tagbytes werden getrennt verifiziert.

Die Releaseveröffentlichung installiert oder startet auf der vorhandenen HA-Instanz nichts erneut. Ein regulärer Installer-/Marketplace-/OAuth-/Original→Fork-Quellenwechsel ist damit nicht neu abgenommen; ein veröffentlichtes Release kann dort erst nach dem üblichen Aktualisieren der Quelle sichtbar werden.


## Wartungsstand auf main – 21. Dezember 2026

Dieser Abschnitt dokumentiert die Laufzeitabnahme der zunächst auf `main` veröffentlichten Wartung. Version0.2.1 übernimmt genau diese Python-/Kartenbytes; allein die Manifestversion und Releaseanleitung ändern sich. Der alte Tag `v0.2.0` bleibt historisch unverändert.

- Unabhängiges Review des fünf Dateien umfassenden Laufzeitdeltas einschließlich Nachreview abgeschlossen. Zwei vorbestehende Schnittstellenbefunde zunächst rot reproduziert und behoben: Zwischenstände bzw. ungültige Torpaare dürfen nicht als normale Endresultate in kompakten Spieltagsdaten erscheinen. Kein offener Sicherheits-/Logikbefund im abgegrenzten Diff; kein vollständiger Sicherheits-/Abhängigkeitsaudit.
- Eingefrorener, live abgenommener Laufzeitstand: **462 Pythonfälle jeweils unter 3.13/3.14, 215 Nodefälle, drei JS-Syntaxprüfungen**. Native HA2026.12.3-Prüfung mit echten Flows, Kalendern, Diensten, veröffentlichten Entityattributen und neuen Prozess: **55/55 + 55/55**. Unverändertes v0.2.0 gesondert nativ auf HA2026.12.2 und2026.12.3 jeweils45+45 geprüft. Keine Testmatrix über alle Coreversionen.
- Nach geordneter Integrations-/Objektsicherung fünf Dateien gezielt in der Referenzinstallation aktiviert, genau ein Core-Neustart mit beobachtetem Ausfall und geladenem Wiederanlauf. **35/35 lesende Nachherprüfungen**:57exakte Quellen,29verfügbareEntitäten,zweigeladeneEinträge, Rangslot-/Statistik-/Ligaspielplanvertrag und Kalender-/Konfigurationserhalt.48lokale Einbau-/Publikations-/Semantiktests sichern den Einbauhelfer, nicht als Integrationstests mitzählen.
- Native Browserprüfungen der Ligatabelle bei320/390/1100px sowie zehn reale Browserfälle des Spielplankartenverbrauchers. Nach Einbau eigene Nutzeransicht für Teamkarte, Spielplan und seitlich erreichbare rechte Tabellenspalten bestätigt. Das ist keine automatisierte vollständige Companion-/Touch-/Tastaturmatrix.
- Veröffentlichungsbaum übernimmt dieselben57Runtimequellen und Regressionstests bytegenau; zusätzlich aktuelle Dokumentation. Lokale Tests des endgültigen Sourceexports und GitHub-CI sind getrennte Belege. Ein Sourcecommit ist kein neuer Tag-/Marketplace-Installer-/Migrationsnachweis.
- Grenzen: keine pauschale Voll-Lintfreiheit; gezielte bisherige Ruffbefunde bleiben. Keine Sicherheitsentwarnung für die ganze HA-Instanz; tatsächliche Produktionspaket-/Importinventarisierung war mit dem verfügbaren Zugriff nicht möglich. Kein produktiver Bibliothekstausch oder Crash-/Exploitversuch. Unbelegte Absagecodes, sonstige Tabellenkennzahlen, Saisonwechsel und vollständige Quellenmigration bleiben getrennt.

## Historischer Prüfstand0.2.0

Stand: **8. Dezember2026**. Der Runtimeumfang umfasst Diensthandlerreparatur, Teamkartenrang, optionales `appearance: screenshot` sowie Datenfrische/konservativen Spielstatus. Gegenüber dem live abgenommenen Code ändert die Versionierung nur `manifest.json`; keine neue Produktfunktion durch die Veröffentlichung.

## Aktuelle Nachweise und Grenzen

- Gebundener Laufzeitkandidat:426Python-Stub-/Loopbackfälle jePython3.13/3.14 und214Nodefälle. Die Versions-/Changelogregression wurde beim Versionswechsel zunächst rot ausgeführt. Finale Veröffentlichungstests müssen aus dem exakt gestagten Export stammen, nicht aus einem verschmutzten Arbeitsbaum.
- Echte native **HA2026.12.0/Frontend20261125.4**:40/40Kriterien im Erstlauf und40/40in einem neuen Prozess; öffentliche Team-/Vereins-/Turnierflows,2Einträge/29verfügbareEntitäten, Kalender, automatische Kartenrouten, drei Dienste jeHTTP200 und erhaltener Folgezustand/Identitäten. Öffentliche Daten regulär geladen; zusätzliche Status-/Fehlerfälle nur in der isolierten Fixture.
- Unabhängige Reviews der Dienst-/Rang-/Optik-/Datenqualitätsumfänge angenommen; unveränderte Runtimebytes tragen diese Reviewbindung weiter. Ein begrenzter Nachreview ist kein vollständiger Sicherheits-/Abhängigkeits-/Historienaudit. Zwei bewusst ausgenommene Zusatzproben für zeitbasierten Health-Spielzähler und Statistik-Zwischenstände blieben rot, nicht als grün/übersprungen umgedeutet.
- Native Frontendmatrix mit Istkarten-/States-Replik: drei Karten auf320/390/1100px, neun Fälle. Teamkarte und Spielplan rendern, Rang und optionale Screenshotoptik erhalten. Tabelle bei320/390px rechts abgeschnitten, bei1100px vollständig. Panelbasierte Nachbildung, nicht sämtliche Originaldashboard-/Companion-Konfigurationen.
- Gezielter Liveeinbau am08.12. nach geprüfter Integrations-/Objektsicherung mit genau einem beobachteten Core-Neustart:25/25lesende Kriterien,2geladeneEinträge/29verfügbareEntitäten,57Sollquellen, Optionen, Registrymetadaten,5Dashboards und Logos erhalten. Produktive validierte Abrufabschlüsse nach Neustart beobachtet. Keine zusätzlichen produktiven Refresh-/Diagnose-/Reloadtests.
- Kurze Nutzer-Funktionskontrolle nach dem Backendeinbau bestätigt Teamkarte, Tabelle und Spielplan. Die abgenommene Teamkartenoptik wurde bei diesem Backendupdate nicht geändert.
- Offen: mobile Tabellenbeschneidung, gemischter Rangslot-/Teamvertrag, Health-Zeitcounter/Statistik-Zwischenstandsheuristik, unbewiesene Absagecodes, Saisonwechsel und vollständige Original→Fork-Migration. Caches bleiben aktiv; Frischezeit ist kein Provideränderungszeitpunkt.
- Dokumentierte Mindestversion bleibt2026.11.0, kein Test jeder Patchversion. Der native Sourcecopytest beweist keine neue Marketplace-Installation dieses Tags. Historische Installerprüfungen früherer Releases gelten nur für jene Tags. Release-Asset-/Remote-CI-Nachweise sind am aktuellen Tag separat zurückzulesen; lokale pytest/Node-Läufe sind keine GitHub-CI.

## Historischer Prüfstand0.1.0

Stand: **16. November 2026**. Version **0.1.0**, Release-Tag **v0.1.0**. Enthalten sind Sicherheits-/API-Basis, individuelle Logoquellen, zentrale Logo-Verwaltung, größere Nächstes-Spiel-Logos und die live abgenommene Härtung. Die Versionsanhebung ändert keinen Python-/Kartencode, sondern Manifest, eine Versionsregression und Dokumentation. Im Releasekandidaten lokal **393 Stub-Python-Tests** erfolgreich; die neue Versions-/Changelog-Regression wurde zunächst rot und nach der Metadatenänderung grün ausgeführt. Das ist keine vollständige Funktions-/Versionsmatrix oder Original→Fork-Migrationsabnahme. Veröffentlichtes Tag, Asset und abschließender Tag-Installationsnachweis gehören jeweils zum [GitHub-Release](https://github.com/Areaman51/hass-handball.net/releases/tag/v0.1.0), nicht zu einer pauschalen Aussage über jeden späteren Main-Commit.

<a id="unveröffentlichter-reparaturstand--23-november-2026"></a>

## Historischer unveröffentlichter Reparaturstand – 23. November2026

Die folgenden Angaben sind der damalige Vor-Live-/Vor-Release-Zustand; Dienstreparatur und Teamkartenrang sind inzwischen in0.2.0 enthalten. Die historischen Grenzen widersprechen nicht dem aktuellen Prüfstand oben.

Gezielte lokale Korrektur ausschließlich der drei Aktionshandlerbindungen in `__init__.py`, ausgehend von `v0.1.0`. Kein Versionsbump, keine Änderung an API, Caches, Entitätsnamen, Optionen oder Karten. **Nicht produktiv eingebaut und nicht veröffentlicht.** Die Versionsanzeige allein unterscheidet den Kandidaten daher nicht vom bisherigen Release.

- Zehn neue Regressionstestfälle rufen die tatsächlich registrierten One-Argument-Handler auf; für Refresh, Diagnose und Reload wurde jeweils zuerst der alte Fehler und danach Erfolg beobachtet. Matching, fehlende Runtime-Daten, unbekannte Teams, Diagnoseargumente, Coroutine-Erkennung und Fehlerweitergabe sind zusätzlich geprüft.
- Der Parent führte aus einem eingefrorenen Codeexport **403 Stub-Python-Tests jeweils unter Python 3.13.5 und 3.14.9** und **144 Node-Tests** aus. Dies sind 403 Testfälle in zwei Interpreterläufen, nicht 806 unterschiedliche Tests. Kein Stub-Test wird als nativer HA-Nachweis ausgegeben.
- Separater nativer Lauf unter **HA 2026.11.2 / Python 3.14.9** mit echten öffentlichen Team-/Vereins- und Turnier-ConfigFlows: zwei Einträge geladen, 29 Entitäten verfügbar, Kalender-API und automatische Kartenrouten erfolgreich. Alle drei Dienste antworteten nach der Korrektur mit HTTP200; nach dem tatsächlichen Eintrags-Reload blieben die Einträge geladen und die Entitätsidentitäten erhalten. Der Erstlauf bestand 15 Prüfschritte.
- Nach frischem Prozess erneut alle drei Dienste erfolgreich, Eintrags- und Entitätsidentitäten erhalten. Providerantworten wurden nicht durch Testdaten ersetzt. Die Testinstanz war isoliert und ausschließlich über Loopback erreichbar.
- Die unveränderte Releasebasis lieferte mit derselben nativen Prüfung zuvor dreimal HTTP500. Damit ist der Unterschied an der echten Dienstgrenze belegt, nicht bloß durch erfolgreiche Registrierung.
- Keine pauschale vollständige Funktionsmatrix, Browser-/Companion-Abnahme, Marketplace-Installation, Produktionsabnahme oder Veröffentlichungsfreigabe. Die folgenden historischen Abschnitte beschreiben weiterhin ihre damaligen Quellstände.

## Historische Härtung und gezielter Live-Pilot – 15./16. November 2026

Lokale Implementierung, Parent-Gesamtprüfungen und unabhängige Nachreviews abgeschlossen. Das erste HTTP-Nachreview fand trotz grüner Tests eine Cache-Regression bei numerischen Phasen-IDs; der gezielte zweite Fix ist unabhängig nachgeprüft und geschlossen. Anschließend sechs Laufzeitpfade nach Sicherung mit genau einem genehmigten Core-Neustart gezielt in HA2026.11.1 aktiviert und alle Quelldateien zurückgelesen. Bestehende Einträge, reguläre Daten, Optionen, Dashboards und Logos erhalten; eigene Nutzeransicht am 16. November bestätigt. Kein bestätigter offener Sicherheits-/Logikblocker im geprüften Umfang; keine vollständige Sicherheitsgarantie, Quellenmigration oder stabile Releasefreigabe.

- Erster eingefrorener Gesamtexport vor Reviewkorrekturen: **337 Python- und 144 Node-Tests bestanden**. Nach den Korrekturen im zusammengeführten Arbeitsstand vom Parent erneut **371 Python- und 144 Node-Tests bestanden**. Die ursprünglichen 155 Python-Tests wurden vor der Umsetzung separat als unveränderte Baseline ausgeführt; Fehlerkorrekturen sind mit echten Rot-/Grün-Läufen belegt.
- Abschließender eingefrorener Gesamtstand nach dem Identifierfix: **389 Stub- und 144 Node-Tests bestanden**, vom Parent selbst ausgeführt. Originale String-/Integer-IDs bleiben erhalten; native Team-/Club-Folgeupdates behalten Tabellenplätze und nutzen den Cache.
- Nativer HA-2026.11.1-Logo-Smoke: **vier Prüfschritte bestanden**, einschließlich Upload, HTTP-Bildauslieferung, Persistenz und sofortiger Verteilung an vier Sensorquellen. Zusätzlich HTTP-/Pagination-/Fan-out-Tests unter echter HA-Umgebung; die native Umgebung ist keine produktive Instanz.
- Abschließend **202 native HTTP-Zieltests bestanden** (184 vor den neuen Identifierfällen); nach Upload-Korrektur zusätzlich **sechs native Cancellationtests bestanden**. Ein zusätzlicher nativer Gesamtlauf aller Stub-Tests ist wegen Logo-/Options-Fixtures mit Stubannahmen nicht grün; diese gezielten nativen Ergebnisse sind keine vollständige native Gesamtsuite.
- Ruff E9/F63/F7/F82, JS-Syntax und lokale Actionlint-/ShellCheck-Prüfungen bestanden. Kein Anspruch auf grünes vollständiges Ruff-Regelwerk oder erfolgreiche GitHub-CI.
- Bandit ohne Scanfehler und ohne High-/Medium-Treffer; zwei Low-Kandidaten im HTTP-Client sind weiterhin der interne Token-Cache-Schlüssel und eine feste öffentliche Bootstrap-Adresse, keine Kennwörter.
- Grenzen und Verhalten bei Überschreitung sowie Upload-Kompatibilität: [Härtung und Live-Abnahme](sicherheit-haertung.md). Der gezielte Backendpilot ist keine vollständige Marketplace-/Migrations- oder Releaseabnahme.

## Distributionsprüfung – benutzerdefinierte Quelle

Der echte eingebaute Installer von HA2026.11.1 wurde nach einem Vorabtest auch gegen den tatsächlich veröffentlichten Härtungs-Main `ac210c3cfc6e014bed58c011b81595667338f698` geprüft: **56 Quelldateien vollständig bytegleich** zu öffentlichem Commitbaum und finalem Prüfcommit; echter öffentlicher Vereins-/Team-Konfigurationsflow, Eintrag `loaded`, **zwölf verfügbare Entitäten**. Ein frischer HA-Prozess erhielt denselben Eintrag und identische Entitäts-IDs. Alle drei Karten standen automatisch im echten Frontend-HTML; sechs HTTP-/Byteprüfungen erfolgreich, Lovelace-Ressourcenliste leer. Kein manuelles Dateikopieren oder Ressourcenanlegen. Das ist der Nachweis dieses Härtungsstands, nicht automatisch die Abnahme eines neuen Release-Tags.

**API-/Authentifizierungsgrenze:** kein vollständiger visueller UI-/OAuth-Durchlauf. Ohne Marketplace-GitHub-Verbindung wurde das Hinzufügen über den echten WebSocket-Handler mit `github_not_connected` abgewiesen; die isolierte Prüfung registrierte die öffentliche Quelle über die niedrigere native Manager-API und benutzte danach den echten Installerhandler. Nach tatsächlich erschöpftem anonymem GitHub-Limit nutzte der abschließende Lauf die bereits autorisierte CLI-Verbindung ausschließlich im Speicher für echte GitHub-Lesezugriffe des unveränderten nativen SDK. Keine neue OAuth-Anfrage und keine Tokenkopie in HA-Storage. Dieser authentifizierte native Installerlauf bestand; nicht als anonymer oder vollständiger UI-Flow ausgegeben.

Die ersten echten GitHub-Validierungen fanden fehlende Repository-Themen und eine überflüssige Manifest-Requirement-Deklaration von `aiohttp`. Themen wurden ergänzt, der doppelte Core-Paketeintrag entfernt; Python-/Kartencode blieb unverändert. Die Korrektur ist mit zuerst roter, danach grüner Metadatenregression belegt. Danach lokal **392 Python-/144 Node-Tests** sowie der native Vier-Schritte-Logo-Smoke bestanden. Die echten **HACS-/hassfest-Prüfungen des PR-Heads und Härtungs-Main sind ebenfalls erfolgreich**; der GitHub-Prüfstatus neuer Releasecommits ist separat zu prüfen. Lokale Regressionstests werden dadurch nicht zur GitHub-CI umetikettiert.

Der vollständige Wechsel einer bestehenden Originalquelle, Domainbesitzübernahme und visuelle Clientabnahme sind dadurch weiterhin nicht geprüft.

## Zentrale Logo-Verwaltung – 12. November 2026

- `python -m pytest -q`: **155 bestanden** mit der Stub-Testumgebung.
- `node --test tests/test_card_security.js tests/test_logo_overrides.js tests/test_central_logo_cards.js tests/test_next_match_logo_size.js`: **144 bestanden**, kein Fehler oder übersprungener Fall. Node-VM-/DOM-Doubles sind keine Browserabnahme. Vier ergänzte Größenregressionen prüfen echte generierte Karten-CSS/Markups: Nächstes Spiel mit Bildern/Platzhaltern 64×64, Live-Ticker weiterhin 40×40.
- `ruff check --select E9,F63,F7,F82 custom_components tests` sowie Syntaxprüfungen der drei JavaScript-Karten: erfolgreich. Nur die genannten Ruff-Regeln sind damit geprüft.
- Vier native Prüfschritte mit **HA 2026.11.0 / Python 3.14.9** bestanden: echte Sensoren erhalten die Zuordnungen; nativer URL-Optionsflow; nativer PNG-Upload mit erfolgreicher HTTP-Auslieferung; bestätigte Rückkehr zum API-Original. Der Upload funktioniert auch, wenn beim Frontendstart noch kein allgemeiner `/local`-Pfad vorhanden war. Die Fixture verwendet synthetische Config-Entries und Coordinator-Daten, nicht die vollständige API-Einrichtung.
- Zusätzlich den echten deutschen Optionsdialog im Chromium bedient: Mannschaft ausgewählt, eigene synthetische PNG-Datei hochgeladen und gespeichert. Neue Zuordnung und Revision bei **vier Sensorquellen** zurückgelesen, ohne API-Neuabfrage oder Neustart.
- Alle **drei Karten** in der angemeldeten isolierten HA-Oberfläche bei **390 und 1200 Pixeln** sichtbar geprüft: die zentral hochgeladene Beispielgrafik erscheint in Teamkarte, Tabelle und Spielplan. Bei 390 Pixeln kein horizontaler Seitenüberlauf. Das ist eine gezielte Sichtprüfung, kein behaupteter vollständiger automatisierter Browser-Regressionslauf.
- Im nativen Dialog sichtbare nicht ersetzte Titel-Platzhalter wurden durch statische Titel und dynamische Mannschaftsnamen im Beschreibungstext korrigiert; zwei zusätzliche Sprachregressionen wurden zuerst scheiternd und danach erfolgreich ausgeführt.
- Das unabhängige Backendreview fand einen Listenerfehler nach anfänglich defektem Logo-Speicher. Drei zusätzliche Regressionen prüfen jetzt den echten Integrationscode mit vier Sensorklassen, spätere Store-Reparatur, sofortige Veröffentlichung erst nach erfolgreicher Speicherung, ausbleibende API-/Reload-Aufrufe und korrektes Abmelden. Der Fehler wurde zusätzlich in einer gezielten nativen HA-Prüfung am alten Export reproduziert und nach dem Fix erfolgreich gegengeprüft. Die normale öffentliche Smoke-Fixture behält ihre vier oben genannten Schritte; diese zusätzliche native Recovery-Prüfung war ein gesonderter lokaler Prüflauf.

Die native Fixture und ihre reproduzierbaren Befehle stehen in [Entwicklung](entwicklung.md#nativer-logo-smoke-unter-ha-2026110), die Bedienung in [Vereinslogos](vereinslogos.md). Kein produktiver Backend-Einbau und keine vollständige HACS-/Releaseabnahme durch diese Tests.

## Gezielter Backend-/Kartenpilot – 12. November 2026

- Zusätzlich beide nativen Prüfpfade unter der exakten Pilotversion **HA 2026.11.1** erfolgreich ausgeführt; die isolierte Testumgebung bleibt von der produktiven Instanz getrennt.
- Nach Sicherung 14 gezielte Laufzeitdateien installiert, bestehende Einträge/Optionen/Entitäten erhalten und genau einen Core-Neustart durchgeführt. Beide Integrationseinträge geladen, 29 aktive Entitäten verfügbar, Teamhealth gesund und Konfigurationsprüfung gültig. Manifestmetadaten und Verwaltungsquelle wurden beim Pilot nicht vollständig auf den Fork umgestellt; nur die zusätzliche Upload-Abhängigkeit ergänzt.
- Echte native Optionsflows der Pilotinstanz für Bildadresse, Bildupload und bestätigtes API-Reset durchgeführt. Änderungen sofort bei vier Sensorquellen und anschließend in der persistenten Registry zurückgelesen. Ein vollständiges eigenes Vereinslogo zentral hinterlegt, danach nur die drei bisherigen individuellen Zuordnungen entfernt; übrige Dashboardinhalte durch inversen Vergleich unverändert bestätigt.
- Auslieferung aller drei JS-Dateien mit und ohne aktuelle Versionsquery hashgenau geprüft. Sechs echte Browserfälle mit diesen Bytes, Bildern sowie frischen gespeicherten Kartenkonfigurationen/Entitätsdaten: alle drei Karten bei 390/1100 Pixeln, zentrale Grafik geladen, keine JS-Fehler oder horizontaler Seitenüberlauf. Nächstes-Spiel-Logos 64×64, Tabelle und Spielplan weiterhin 20×20. Separate Kartenhülle; **keine vollständige angemeldete HA-/Companion-App-Abnahme**. Die eigene Clientdarstellung wurde zusätzlich vom Pilotnutzer bestätigt.
- Der Pilot bestätigt diese Funktionen, nicht jede Integrationsfunktion und keinen vollständigen Marketplace-/HACS-Migrationsweg. Keine privaten Grafiken, Entitätskennungen, Zugangsdaten oder Installationssicherungen im Repository.

## Historischer Prüfstand der individuellen Overrides – 11. November 2026

Umgebung: **Python 3.13.5**, frische virtuelle Testumgebung mit den direkten Abhängigkeiten aus `requirements-test.txt`; **Node.js v26.12.1**.

- `python -m pytest -q`: **61 bestanden**. Die Suite verwendet HA-Ersatzmodule; HTTP-Protokolltests nutzen echte lokale aiohttp-Sockets mit kontrollierten Antworten.
- `node --test tests/test_card_security.js tests/test_logo_overrides.js`: **84 bestanden**. Reale Karten-/Editorquellen im Node-VM, simulierte DOM-Grenze; 55 bisherige Sicherheitsregressionen und 29 ergänzende Logo-/Fallback-/Konfigurationsregressionen. Geprüft werden unter anderem Normalisierung, unsichere Bildadressen, fehlende API-Logos, Konfigurationswechsel, begrenzte Fehlerpfade und erneute Konfiguration nach Ladefehlern.
- `node --check` für alle drei mitgelieferten JavaScript-Karten: erfolgreich.
- `ruff check --select E9,F63,F7,F82 custom_components tests`: erfolgreich. Das ist eine gezielte Syntax-/Fehlerklassenprüfung, **kein vollständig grüner Lauf des umfangreichen repositoryweiten Ruff-Regelwerks**.
- Markdown-Verweisziele sowie 14 YAML-Beispiele statisch geprüft; historischer Changelog ab v0.0.31 unverändert erhalten.
- 32 echte Chromium-Fälle mit kontrollierten Testdaten auf 390 und 768 Pixeln erfolgreich: alle drei Karten, gültige/ungültige/fehlende Ersatzquellen, begrenzter Fallback, Zustandsupdates und Konfigurationswechsel. Die lokale Kartenhülle ist kein vollständiges HA-Frontend.
- Nach freigegebenem gezieltem Frontend-Einbau in einer Pilotinstallation drei JS-Dateien und die lokale Bilddatei über die tatsächlich von HA ausgelieferten URLs hashgenau geprüft; gespeicherte Logo-Zuordnungen zurückgelesen und übrige Dashboardinhalte durch inversen Vergleich unverändert bestätigt. HA-Konfigurationsprüfung gültig und laufende Integration gesund, kein Core-Neustart für diesen Eingriff.
- Zusätzlich sechs Browserfälle mit genau diesen HA-ausgelieferten JS-/Bilddateien, den gespeicherten Kartenkonfigurationen und einem frischen Snapshot tatsächlicher Entitätsdaten: alle drei Karten bei 390 und 1100 Pixeln erfolgreich. Separate Kartenhülle; **keine vollständige angemeldete HA-/Companion-App-Abnahme**. Das vollständige Logo wurde geladen, ohne JS-Fehler oder horizontalen Seitenüberlauf.
- Unabhängiges Read-only-Code-/Sicherheitsreview der Logo-Erweiterung ohne Sicherheits- oder Logikbefunde.
- Echter, begrenzter Abruf über den zusammengeführten Client gegen handball.net: Teaminformation, vollständiger Spielplan über zwei Seiten (**26 eindeutige Spiele**, abgeglichen mit der API-Gesamtzahl) und Tabelle (**14 Mannschaften**) erfolgreich, keine HTTP-Fehler. Dies beschreibt einen Abruf ausgewählter Datenpfade, keine dauerhafte Verfügbarkeitszusage.

Für die vier neuen Dekodierungsfälle und die Karten-/URL-Sicherheitsregressionen wurden zuerst scheiternde Tests beobachtet und anschließend die vollständigen Suiten erneut erfolgreich ausgeführt. Testfixtures enthalten künstliche Angriffswerte und künstliche Tokenzeichenketten, keine aus einer privaten HA-Installation übernommenen Zugangsdaten.

## Was damit nicht abgenommen ist

- Kein vollständiger Einrichtungs-/Migrationstest der Gesamtintegration und kein vollständiger Browser-/Frontendtest. Der native Logo-Smoke und die gezielte Logo-Sichtprüfung decken nur ihre genannten Teilpfade ab.
- Kein praktischer Original→Fork-Quellenwechsel und kein vollständiger Update-/Rollback-End-to-End-Test; die native automatische Neuinstallation ist oben separat belegt.
- Keine vollständige Prüfung von Team-/Vereins-/Turnier-Neueinrichtung, Saisonwechsel, Kalenderzeitzonen, allen Live-Funktionen oder allen deklarierten Aktionen.
- Keine Zusage der Aufnahme in den Standardkatalog. Ein reguläres Release `v0.1.0` ist von Katalogaufnahme und vollständiger Funktions-/Migrationsabnahme zu unterscheiden.
- Keine automatisch laufende pytest-/Node-Pipeline auf GitHub: die vorhandenen Workflows führen diese Suiten noch nicht aus. GitHub-Validierungsstatus ist separat am jeweiligen Commit zu prüfen.

Bekannte funktionale Einschränkungen bleiben ausdrücklich dokumentiert: Attributabweichung beim normalen Team-Tabellenplatzsensor und Legacy-Teilnehmerfallback für Turniere ohne Tabelle. Die Handlerbindung der drei Integrationsaktionen ist im oben beschriebenen unveröffentlichten Reparaturstand korrigiert, nicht im unveränderten Release `v0.1.0`. Siehe [Fehlersuche](fehlersuche.md), [Dashboard-Karten](dashboard-karten.md) und [Entwicklung](entwicklung.md).

Die Sicherheitskorrekturen und anschließend die drei Logo-Karten wurden gezielt in einer Pilotinstallation aktiviert und begrenzt geprüft. Das belegt **keinen vollständigen HACS-/Fork-Wechsel** und keine Installation des gesamten Quellbaums einschließlich aller Metadaten. Die Anleitungen zur Neuinstallation, Migration und zum vollständigen Rollback bleiben gesondert abzunehmen.
