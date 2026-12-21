# Datenfrische und Spielstatus – Version0.2.1

## Wartungsstand als Release0.2.1 – 21. Dezember 2026

Die folgenden Änderungen sind in `v0.2.1` enthalten. Sie wurden unabhängig reviewt, nativ auf HA2026.12.3 geprüft, nach freigegebenem Einbau technisch verifiziert und in der eigenen Nutzeransicht bestätigt. Die Versionsanhebung auf0.2.1 ändert gegenüber diesen abgenommenen Python-/Kartenbytes nur das Manifest und aktualisiert die Anleitung. Die Veröffentlichung installiert nichts automatisch auf vorhandenen HA-Instanzen. Aussagen über verbleibende Legacy-Grenzen in der anschließenden **historischen v0.2.0-Dokumentation** beschreiben jenes ältere Tag, nicht0.2.1.

- Health-`played_matches` und die Ligaspielplan-Zähler verwenden bestätigtes `finished`, nicht bloß vergangene Anwurfzeiten. Zukünftige bestätigte Live-/Endstatus zählen nicht als bevorstehend. Die vollständige Matchliste bleibt für Gesamtzahl und Spieltage erhalten. Auch kompakte Spieltags-/Ergebnisdaten behalten `match_status`; die numerischen Ergebnisfelder enthalten ausschließlich bestätigte Endstände mit zwei nichtnegativen Ganzzahlen. Zwischenstände sowie fehlende/ungültige Torpaare werden dort gemeinsam `null`, nicht 0:0. Die unveränderte Spielplankarte zeigt dann die Anwurfzeit statt eines vermeintlichen Endresultats; eine neue Live-Zwischenstandsanzeige ist nicht Teil dieses Wartungsumfangs.
- Teamstatistik wertet ausschließlich bestätigte Endstände mit zwei nichtnegativen Ganzzahl-Torwerten. Zwischenstände und explizites `unknown` gewinnen nie durch alte `Post`-Angaben. Fehlende/ungültige Endresultate zählen in `unscored_finished_matches`, nicht als erfundenes 0:0. `finished_matches` ist die Zahl auswertbarer Endstände; Health zählt dagegen bestätigte Abschlüsse auch ohne verwertbares Resultat. Bevorstehend heißt zukünftiger Anwurf ohne bestätigten Live-/Endstatus; unbekannter Status wird dadurch nicht zu einer bestätigten Spielzusage.
- Bestehende Platzsensoren werden echte Rangslots: aktueller Tabellenrang statt dauerhaft gebundener Startmannschaft. Entity-/Unique-IDs, gespeicherte Namen und Gerätebezug bleiben erhalten. Fehlende oder mehrdeutige Rangpositionen werden unbekannt; ein altes Mannschaftslogo darf nicht weiterverwendet werden. Dies ändert die Bedeutung von Mannschaftsattributen bei Rangwechseln und verlangt vor einem Liveeinbau einen Verbraucheraudit.
- Die Ligatabelle erhält eine horizontal scrollbar ausgeführte, per Tab fokussierbare Region. Keine Spalte wird versteckt und die Schrift nicht künstlich verkleinert. Keine Änderung der Teamkarte, Dashboarddefinitionen, Ressourcenregistrierung, Logos, Optionen oder Abhängigkeiten. Die separate Releaseversion im Manifest ist0.2.1.

Die Berechnung sonstiger Tabellenkennzahlen, Absagecodes, Saisonwechsel und allgemeine Provider-Datenrichtigkeit sind keine neue Vollabnahme. Öffentlicher Prüfumfang und Grenzen: [Prüfstand](docs/pruefstand.md). Private Diagnose-/Konfigurationspakete werden nicht veröffentlicht.

## Historischer veröffentlichter Stand v0.2.0

## Status und Grenzen

Der Laufzeitstand gehört zu0.2.0: unabhängig reviewt, nativ auf HA2026.12.0 geprüft und am08.12. nach gezieltem Liveeinbau technisch und durch eine kurze Nutzer-Funktionskontrolle abgenommen. Die Versionsanhebung ändert gegenüber diesen Python-/Kartenbytes nur das Manifest. Keine ID-/Registry-/Options-/Logo-/Abhängigkeits-/Intervallmigration; kein neuer Poller und keine Benachrichtigungsautomation.

## Frischevertrag

`HandballNetAPI.get_freshness()` liefert Beobachtungen pro **Quellentyp und unveränderter Quell-ID**: `team_schedule`, `team_info`, `league_table`.

- `last_attempt_at`: UTC-Zeit des Abrufversuchs am Clientrand; ein Budget-/Validierungsfehler kann bereits vor dem eigentlichen HTTP-Request abbrechen.
- `last_validated_fetch_at`: UTC-Abschluss eines vollständig geladenen, normalisierten und für den Cache validierten Datenabrufs. Bei paginierten Spielplänen erst nach allen Seiten. Kein bloßer Entity-/Coordinatorzeitstempel und kein providerseitiger Änderungszeitpunkt.
- `last_read_source`: `network` oder `cache`; bei einem Netzfehler beschreibt `network` den versuchten Pfad, nicht dessen Erfolg.
- `last_outcome`: `success`, `cache_hit`, `error`, `unavailable`, `cancelled` oder vorübergehend `pending`.
- `data_age_seconds`: monotones Alter seit dem letzten erfolgreichen validierten Abruf. Änderungen der System-Wanduhr beeinflussen dieses Alter nicht.
- `cache_present`: Eintrag vorhanden; ausdrücklich **keine Aussage**, dass seine TTL noch gültig ist oder der Providerinhalt selbst aktuell ist.
- `last_error`: ausschließlich Fehlerklassentyp, kein Responsebody und keine Zugangsdaten.

Cachetreffer erhöhen weder Versuch- noch Erfolgszeit. Fehler/Teilseitenfehler erhalten letzte Erfolgszeit und vorherige Daten im API-Cache; abgelaufene Daten werden dadurch nicht heimlich als frischer Erfolg ausgeliefert. Leere gültige Spielpläne sind erfolgreiche Abrufe; fehlende Teamdatensätze bleiben `unavailable`. Nach Neustart ist die Beobachtung unbekannt statt aus Entityzeiten rekonstruiert. Die Instrumentierung hält höchstens 128 FIFO-Beobachtungen; nach Verdrängung ist die Historie der betreffenden Quelle nicht mehr belegt.

Die API-Beobachtungen stehen in der Diagnose auch unabhängig vom letzten Coordinatorerfolg zur Verfügung. Bestehende Team-Health-Attribute enthalten nur zugehörige Teamquellen und die richtige Ligaquelle, einschließlich getrennter ID-Namensräume. `fetched_at` bleibt als Legacy-Verarbeitungszeit erhalten; zusätzlich benennt `processed_at` diese Bedeutung ausdrücklich. Health-Attribute aktualisieren sich im normalen HA-Zyklus, nicht durch einen neuen Timer.

## Ehrlicher Spielstatus

Kanonisches `match_status` wird vom API-Normalisierer durch die reduzierte Team-/Turnierdarstellung weitergegeben:

- `is_finished is True` → `finished`; Abschluss hat Vorrang vor widersprüchlichem Liveflag.
- `is_live is True` und `is_finished is False` → `live`.
- beobachtetes `short_name == PEN` zusammen mit beiden explizit falschen Flags → `scheduled`.
- übrige oder fehlende Angaben → `unknown`. Strings/Zahlen sind keine boolesche Bestätigung.

**Keine ungeprüfte Absagecode-Zuordnung.** Die echte öffentliche Stichprobe belegt FIN/PEN und die booleschen Statusfelder, aber keinen Absagefall und keinen tatsächlich laufenden Fall. Andere Codes bleiben unbekannt. Das ist eine bewusste offene Vertragsgrenze, keine vollständige Statuskatalog-Abnahme. Alte explizite normalisierte `Post`/`Live`-Fixtures werden nur ohne vorhandenes kanonisches Feld kompatibel gelesen.

Coordinator und Live-Binärsensor erfinden kein Live mehr aus einem Zweistundenfenster. Beide Kalenderpfade verwenden für das LIVE-Label denselben bestätigten Status; die bisherige zweistündige Terminspanne bleibt unverändert. „Letztes Spiel“ verlangt einen bestätigten Abschluss statt bloß einen vergangenen Anwurf. Ein zukünftiges abgeschlossenes Spiel wird nicht als nächstes Spiel ausgewählt.

## Eng begrenzte Reviewkorrekturen

Der erste Reviewzyklus korrigiert zusätzlich vier reproduzierte Befunde: Cache-Budgetfehler werden als fehlgeschlagener Cache-Leseversuch beobachtet; Diagnosewerte enthalten keinen Provider-Fehlerantworttext; der Alle-Spiele-Sensor respektiert absichtlich fehlende Coordinator-Auswahlen und kanonische Abschlussstatus; das oberste Turnier-Liveflag stimmt mit den bestätigten Spielen überein. Dafür kommt `sensors/team/all_games_sensor.py` zur Laufzeit-Allowlist hinzu. Bestehende zeitbasierte Health-Zähler und die dokumentierte Statistikheuristik bleiben getrennte Legacy-Grenzen, nicht still reparierte Zusatzfunktionen.

Dauerhafte Reproduktionen stehen unter `contract_tests/`; vollständiger lokaler Befehl: `python -m pytest -q tests contract_tests`. Diese erweiterten HA-Import-Stubs sind als eigene Testgrenze gekennzeichnet und kein Core-Bootstrap.

## Prüfungen und verbleibende Grenzen

Python-Tests nutzen echte Loopback-HTTP-Antworten an der Clientgrenze und HA-Stubs für die Integrationsumgebung. Separate Entity-Proben mit synthetischen Daten und vollständige native Core-Läufe sind verschiedene Nachweise. Der vollständige isolierte Core2026.12.0 wurde mit echten öffentlichen Konfigurationsflows, Diensten, Kalendern und neuem Prozess geprüft; Status-/Fehlerfälle wurden ausschließlich dort kontrolliert injiziert. Details: [Prüfstand](docs/pruefstand.md).

Die Liveprüfung belegte unter anderem erhaltene29Entitätsidentitäten,2geladeneEinträge, erhaltene Optionen/Dashboards/Logos und echte validierte Abrufabschlüsse nach dem Neustart. Die kurze Nutzerkontrolle bestätigt die normale Präsenz der Karten, nicht sämtliche Statuskombinationen oder einen vollständigen Installations-/Migrationsweg. Offen bleiben insbesondere zeitbasierter Health-`played_matches`, Statistikwertung von Zwischenständen, mobile Tabellenbeschneidung und Rangslotsemantik. Keine vollständige Absagestatus- oder allgemeine Aktualitätsgarantie.