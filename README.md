# Handball.net Community für Home Assistant

> **Wartungsstand auf `main`, 21. Dezember 2026:** Die folgenden Korrekturen sind im Quellbranch enthalten, aber **nicht im unveränderten Release-Tag `v0.2.0`**: horizontal erreichbare Ligatabelle, echte Rangslots sowie bestätigte Endstände für Health, Statistik und Ligaspielplan. Der Stand ist unabhängig reviewt, auf HA 2026.12.3 nativ und nach Liveeinbau technisch sowie durch die eigene Nutzeransicht abgenommen. **Kein neues Release/Tag und kein Versionsbump durch dieses Source-Update.** Details: [Prüfstand](docs/pruefstand.md) und [Datenvertrag](DATENQUALITAET.md).

Spielpläne, Tabellen, Mannschaften und Kalender von **handball.net** in Home Assistant – mit drei mitgelieferten Dashboard-Karten.

**Community-Fork:** [Areaman51/hass-handball.net](https://github.com/Areaman51/hass-handball.net)

**Basis und Dank:** [miggi92/hass-handball.net](https://github.com/miggi92/hass-handball.net), veröffentlicht unter der [MIT-Lizenz](LICENSE). Die ursprünglichen Urheber- und Lizenzhinweise bleiben erhalten.

Dieser Fork führt Verbesserungen aus der PR-88-Historie, zusätzliche Reparaturen am API-Zugriff und Sicherheits-/Robustheitskorrekturen zusammen. Der öffentliche Source-Stand ist dadurch nicht vollständig bytegleich mit einer unverändert weiterlaufenden HA-Installation; eine Prüfung des Ausgangsstands belegt keine Ausrollung dieser zusätzlichen Änderungen. Er ist ein eigenständiges Community-Angebot, keine offizielle Integration von handball.net oder Home Assistant. Damit ist **keine Aussage über eine Aufgabe des Originalprojekts** verbunden. Zusammenarbeit mit dem Originalprojekt und anderen Beitragenden ist ausdrücklich willkommen.

> **Version `0.2.0` – Datenfrische, bestätigter Spielstatus und Teamkartenreparatur:** [Release `v0.2.0`](https://github.com/Areaman51/hass-handball.net/releases/tag/v0.2.0).
> Der Laufzeitstand ist nativ auf HA2026.12.0 sowie nach gezieltem Liveeinbau technisch und in einer kurzen Nutzer-Funktionskontrolle geprüft. Das ist keine vollständige Funktions-/Versionsmatrix oder Abnahme einer Original→Fork-Migration. Vor einem Umstieg [Backup, Umstieg und Rollback](docs/installation-und-umstieg.md) lesen. Bestehende Konfigurationseinträge **nicht löschen**.

[English summary](docs/README.en.md) · [Änderungen](CHANGELOG.md) · [Mitmachen](CONTRIBUTING.md) · [Sicherheit und historische Daten](SECURITY.md)

## Inhalt

- [Funktionen und Grenzen](#funktionen-und-grenzen)
- [Installation](#installation)
- [Neueinrichtung](#neueinrichtung)
- [Optionen und Saisonwechsel](#optionen-und-saisonwechsel)
- [Entitäten](#entitäten)
- [Dashboard-Karten](#dashboard-karten)
- [Aktualisierung und Fehlersuche](#aktualisierung-und-fehlersuche)
- [Dokumentation und Entwicklung](#dokumentation-und-entwicklung)
- [Lizenz und Unterstützung](#lizenz-und-unterstützung)

## Funktionen und Grenzen

- Einzelnes Team per aktueller Team-ID oder Vereinssuche einrichten.
- Einen Verein mit einer oder mehreren ausgewählten Mannschaften verwalten; zusätzliche Vereinsübersicht mit nächsten Spielen und Logos.
- Liga/Turnier über Verein und Team oder über Wettbewerb und Staffel auswählen.
- Pro Team Spiel-, Statistik-, Tabellen-, Gesundheits- und Live-Sensoren sowie einen Spielplankalender bereitstellen.
- Turniertabelle, Spielplan nach Spieltagen und Kalender anzeigen; bei fehlender Tabelle einen Hilfssensor für verbleibende Teams anlegen.
- Mitgelieferte Karten: `handball-team-card`, `handball-tournament-table-card`, `handball-schedule-card`.
- Eigene Vereinsbilder zentral über **Optionen → Logos verwalten** auswählen, hochladen oder per Bildadresse hinterlegen; [Anleitung und Datenschutz](docs/vereinslogos.md). Individuelle `logo_overrides` je Karte bleiben als Ausnahme erhalten.
- API-Fehler protokollieren und Diagnosedaten zum Prüfen bereitstellen.
- Tatsächliche validierte Abrufzeiten, Cachetreffer und monotones Datenalter getrennt in Diagnose/Health ausweisen; [Frische- und Statusvertrag](DATENQUALITAET.md).
- Rangdarstellung mit dem regulären Team-Tabellenplatzsensor und optionaler Screenshotoptik (`appearance: screenshot`) der Teamkarte.

Die Daten kommen von einem externen Dienst. Vollständigkeit, Verfügbarkeit und Live-Aktualität sind nicht garantiert. **LIVE verlangt bestätigte Providerflags**, nicht nur einen vergangenen Anwurf; unbelegte Status-/Absagecodes bleiben unbekannt. Caches begrenzen weiterhin die Aktualität. Die genannten Tabellen-/Rangslot-/Zählerkorrekturen gelten für den Wartungsstand auf `main`, noch nicht für das ältere Tag `v0.2.0`. Ein Legacy-Pokal-Teilnehmerfallback, sonstige Tabellenkennzahlen, unbekannte Absagecodes und allgemeine Provider-Datenrichtigkeit bleiben begrenzt. Details: [Datenqualität](DATENQUALITAET.md), [Entitäten](docs/entitaeten.md), [Karten](docs/dashboard-karten.md).

## Installation

Voraussetzungen: eine gesicherte Home-Assistant-Installation und ausgehender HTTPS-Zugriff auf handball.net. `hacs.json` nennt Home Assistant **2026.11.0** als Mindestversion; der aktuelle Laufzeitstand wurde gezielt nativ auf **2026.12.0** geprüft, nicht auf jeder Version dazwischen.

<a id="marketplace-als-benutzerdefiniertes-repository--migration-noch-ungetestet"></a>

### Empfohlen: benutzerdefiniertes Repository – ohne Dateikopieren

**Eine Aufnahme in den Standardkatalog ist dafür nicht nötig.** Der ab Home Assistant 2026.11 eingebaute Marketplace kann dieses öffentliche Repository selbst installieren und aktualisieren. Es müssen weder HACS separat installiert noch ZIP-Dateien heruntergeladen, Python-Dateien kopiert oder zusätzliche Kartenpakete installiert werden.

[![Repository im Marketplace öffnen](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=Areaman51&repository=hass-handball.net&category=integration)

1. Den Button öffnen und die eigene Home-Assistant-Instanz auswählen. Alternativ **Einstellungen → Marketplace → Aus Link hinzufügen** öffnen; die Bezeichnung kann je nach Sprache leicht abweichen.
2. Als Repository `https://github.com/Areaman51/hass-handball.net` angeben und **Integration** wählen, falls nach einer Kategorie gefragt wird. Das ist die Quelle des Forks, nicht das Originalrepository.
3. Falls nötig die Marketplace-Warnung bestätigen und die angebotene **GitHub-Verbindung** herstellen. Diese Verbindung gehört zu deiner HA-Instanz; kein persönlicher Token wird in dieser Integration eingetragen.
4. Quelle hinzufügen, ihre Repositoryseite öffnen und **Installieren** wählen; für diesen Stand die reguläre Version **`v0.2.0`** verwenden. Der Marketplace übernimmt Download und Dateiablage.
5. Falls Home Assistant einen Neustart verlangt, diesen über die Oberfläche durchführen. Nach einem Integrationsupdate HA neu starten und den Browser beziehungsweise die Companion-App neu laden.
6. Bei einer **Neuinstallation** über **Einstellungen → Geräte & Dienste → Integration hinzufügen → Handball.net** ein Team, einen Verein oder eine Liga einrichten; siehe [Neueinrichtung](#neueinrichtung). Vorhandene Einträge bei einem Quellenwechsel nicht erneut anlegen.

**Die drei Dashboard-Karten kommen mit.** Die Integration stellt deren JavaScript beim Laden automatisch bereit. Kein separates Frontend-Repository und kein händischer Eintrag unter Dashboard-Ressourcen ist erforderlich. Die gewünschte Karte und ihre Entitäten müssen anschließend im eigenen Dashboard ausgewählt beziehungsweise konfiguriert werden; das ist Einrichtung, keine zusätzliche Installation. Beispiele stehen unter [Dashboard-Karten](#dashboard-karten).

Für einen reproduzierbaren Stand **`v0.2.0`** statt des beweglichen Entwicklungsbranches `main` wählen. Tag und Manifest führen dieselbe Version (`v0.2.0` / `0.2.0`). `zip_release: false` bleibt bewusst erhalten: der Marketplace installiert die Quelldateien dieses Tags; das zusätzliche `handballnet.zip` ist dafür nicht erforderlich. Hinweise: [offizielle Marketplace-Anleitung](https://www.home-assistant.io/integrations/marketplace/) und [Releases](https://contributors.home-assistant.io/marketplace/guides/releases/). Die historischen Installerprüfungen früherer Tags sind kein neuer Nachweis für dieses Tag; aktuelle Grenzen stehen im [Prüfstand](docs/pruefstand.md).

**Bestehendes Original nicht parallel installieren oder löschen.** Original und Fork nutzen dieselbe Domain `handballnet`. Der kontrollierte Wechsel einer schon verwalteten Originalinstallation ist separat abzunehmen und bislang nicht praktisch getestet. Insbesondere nicht „Integration löschen“ oder „Löschen und deinstallieren“ wählen, um den Fork freizuschalten. Erst [Backup, Quellenwechsel und Rückweg](docs/installation-und-umstieg.md) lesen.

### Manueller Ausweichweg

Nur falls die automatische Route nicht zur Verfügung steht oder für Entwicklungstests bewusst umgangen werden soll: [manuelle Source-Installation](docs/installation-und-umstieg.md#neue-manuelle-installation). Sie ist **nicht** der normale Installationsweg und keine Voraussetzung für die benutzerdefinierte Quelle.

## Neueinrichtung

Die Integration wird über die Oberfläche eingerichtet, **nicht über `configuration.yaml`**:

1. **Einstellungen → Geräte & Dienste → Integration hinzufügen** öffnen und nach **Handball.net** suchen. Bezeichnungen können je nach HA-Version/Sprache leicht abweichen.
2. Im ersten Dialog **Team** oder **Tournament/Turnier** wählen. „Verein“ ist kein eigener Startpunkt.
3. Bei Bedarf die Intervalle anpassen: `update_interval` standardmäßig **3600 Sekunden**, `update_interval_live` **15 Sekunden**. Zunächst die Standardwerte verwenden; keine Null- oder Negativwerte eingeben.

### Einzelnes Team per ID

Unter **Team** den Modus **Manual Team ID** wählen und die **aktuelle** Team-ID aus handball.net eintragen, keine vollständige URL. Der Code prüft die ID über den Team-Endpunkt. Historische IDs im Format `id.…` aus der alten API sind keine verlässliche Vorlage für die heutige API. Wenn die ID unklar ist, die Vereinssuche nutzen.

### Verein mit ausgewählten Teams

1. **Team → Search by Club** wählen.
2. Im Feld Vereinsname mindestens zwei Zeichen eingeben.
3. Den passenden Verein aus den Suchergebnissen auswählen, gegebenenfalls den Verband beachten.
4. Eine oder mehrere Mannschaften in der Mehrfachauswahl markieren. Altersklasse, Geschlecht und gegebenenfalls Wettbewerb helfen bei der Unterscheidung.
5. Bestätigen. Es entsteht ein **Vereinseintrag** mit den ausgewählten Teams und einer Vereinsübersicht – auch wenn nur ein Team ausgewählt wurde.

Ein bereits als Einzelteam oder in einem Verein konfiguriertes Team wird bei einer weiteren Auswahl als Duplikat abgewiesen. Für mehrere Mannschaften desselben Vereins daher vorzugsweise die Auswahl des vorhandenen Vereinseintrags ändern.

### Turnier, Liga oder Staffel

Unter **Tournament/Turnier** stehen zwei Wege zur Verfügung:

- **Search by Club:** Verein suchen → Verein auswählen → ein Team auswählen. Die Integration übernimmt die Phase aus dem ersten von der API gelieferten Spiel dieses Teams. Gibt es noch keinen Spielplan oder spielt das Team in mehreren Wettbewerben, kann dieser Weg ungeeignet sein.
- **Search by Competition:** Wettbewerbsnamen mit mindestens zwei Zeichen suchen → Wettbewerb auswählen → Phase/Staffel auswählen. Damit lässt sich die gewünschte Gruppe gezielter festlegen.

Intern bezeichnet `tournament_id` hier die **Phase/Staffel**, nicht die übergeordnete Wettbewerbs-ID. Eine freie manuelle Turnier-ID-Eingabe ist im aktuellen Einrichtungsdialog nicht implementiert.

## Optionen und Saisonwechsel

- **Optionen/Konfigurieren → Abfrageintervalle:** `update_interval` und `update_interval_live` als positive ganze Sekundenwerte ändern. Andere gespeicherte Optionen bleiben erhalten. Weil der Coordinator seine Intervalle bei der Erstellung einliest, den Eintrag anschließend neu laden, falls die Änderung nicht wirksam wird.
- **Optionen/Konfigurieren → Logos verwalten:** zentrale Mannschaftszuordnung für alle drei Karten und alle Einträge. Bildadresse setzen, geprüfte PNG-/JPEG-/WebP-Datei hochladen oder nach Bestätigung aufs API-Original zurücksetzen. Logoänderungen erhalten die Abfrageintervalle und lösen keinen API-Refresh oder Neustart aus; [Anleitung](docs/vereinslogos.md).
- **Neu konfigurieren:** Für Einzelteam- und Vereinseinträge implementiert. Eine Team-ID lässt sich manuell neu prüfen; eine Vereinssuche mit Teamauswahl speichert einen Vereinseintrag. Beim vorhandenen Verein wird nach Möglichkeit direkt die aktuelle Mannschaftsliste angeboten.
- Es gibt **keinen automatischen garantierten Saisonwechsel**, keinen Saisonwähler und keine implementierte Turnier-Neukonfiguration. Eine neue Staffel bei Bedarf als zusätzlichen Turniereintrag einrichten, Verweise prüfen und den alten Eintrag zunächst erhalten.
- Änderungen an Teamnamen, Auswahl oder Eintragsart können Entitäts-/Gerätezuordnungen beeinflussen. Vor Saisonänderungen sichern und Dashboard-/Automationsverweise anschließend kontrollieren; dauerhafte ID-Stabilität wird nicht zugesagt.

Die technischen Schlüssel und Grenzen erläutert [Konfiguration und Saisonwechsel](docs/konfiguration.md).

## Entitäten

| Einrichtung | Bereitgestellte Daten |
|---|---|
| Einzelteam | Neun Sensoren: Alle Spiele, Heimspiel, Auswärtsspiel, Nächstes Spiel, Statistik, Tabellenplatz, Live-Ticker, Live Events, Health; außerdem ein Live-Binärsensor und ein Kalender |
| Verein | Dieselben Entitäten für jedes ausgewählte Team plus ein Vereinsübersichtssensor |
| Turnier/Staffel | Tabelle, Spielplan-Sensor und Kalender; Positionssensoren aus den beim Einrichten vorhandenen Tabellenzeilen; ohne Tabelle zusätzlich „Verbleibende Teams“ |

Alle Beispiel-Entitätsnamen in dieser Dokumentation sind **fiktiv**. Die tatsächlichen IDs in Home Assistant prüfen und in den Beispielen ersetzen. Attribute sind teils strukturierte Objekte, nicht bloß Text. Insbesondere unterscheiden sich Teamobjekte im Nächste-Spiel-Sensor von den Zeichenketten im Heim-/Auswärtsspiel-Sensor.

Vollständige Übersicht mit Attributen, Zeitformaten und Einschränkungen: [Entitäten und Kalender](docs/entitaeten.md).

## Dashboard-Karten

Die Integration stellt die drei JavaScript-Dateien selbst bereit und bindet sie beim Laden des Backends über `add_extra_js_url` ein. Dafür werden weder `button-card` noch andere zusätzliche Karten benötigt. Nach Installation/Update Home Assistant neu starten und das Dashboard im Browser neu laden.

Im Dashboard eine manuelle Karte hinzufügen und ihre YAML-Konfiguration bearbeiten. Folgendes Beispiel nutzt nur den Nächste-Spiel- und Live-Ticker-Sensor:

```yaml
type: custom:handball-team-card
title: SG Beispielstadt
next_match_entity: sensor.sg_beispielstadt_naechstes_spiel
live_ticker_entity: sensor.sg_beispielstadt_live_ticker
```

Für eine **Turniereinrichtung**:

```yaml
type: custom:handball-tournament-table-card
entity: sensor.beispielliga_tabelle
title: Beispielliga
highlight_team: SG Beispielstadt
show_logo: true
```

```yaml
type: custom:handball-schedule-card
entity: sensor.beispielliga_spielplan
table_entity: sensor.beispielliga_tabelle
title: Beispielliga
highlight_team: SG Beispielstadt
```

`table_position_entity` liest den Rang jetzt aus dem tatsächlichen Sensorzustand. Ein Attributfallback greift nur bei fehlendem State, nicht bei `unknown` oder `unavailable`. Für die optionale weiße/türkise Kartenoptik `appearance: screenshot` ergänzen; ohne Angabe bleibt das HA-Theme maßgeblich. Beispiele und offene mobile Tabellen-/Rangslotgrenzen: [Kartenanleitung](docs/dashboard-karten.md). Vorschaudaten bleiben kein Funktionsnachweis.

### Vereinslogos austauschen

Bereits beschnittene oder mit einem unerwünschten Hintergrund gelieferte API-Logos lassen sich in **allen drei Karten** durch eine eigene vorhandene Bildquelle ersetzen. Empfohlen ist die [zentrale Logo-Verwaltung in der Integration](docs/vereinslogos.md): einmal einstellen, in Teamkarte, Tabelle und Spielplan verwenden. Bestehende individuelle Ausnahmen unter `logo_overrides` bleiben vorrangig erhalten; die [Kartenanleitung](docs/dashboard-karten.md#schritt-für-schritt-ein-logo-austauschen) erklärt diesen manuellen Weg einschließlich lokaler Dateien, Browsercache und Rückkehr zum API-Logo.

## Aktualisierung und Fehlersuche

Ein Coordinator bündelt die Abfragen je Eintrag. Team-/Vereinseinträge wechseln nach Erkennung eines laufenden Spiels vom Standard- auf das Live-Intervall. **Das ist kein Push-Dienst:** Spielpläne und Tabellen werden zusätzlich bis zu eine Stunde, Teaminformationen bis zu sechs Stunden gecacht. Der schnelle Live-Takt gilt nicht automatisch für alle Ergebnisdaten. Turniere bleiben im normalen Coordinator-Takt; ein Spielbeginn wird bei langem Standardintervall nicht sekundengenau erkannt.

Bei Fehlern:

1. Prüfen, ob das betroffene Team/die Staffel auf handball.net Daten hat.
2. Home-Assistant-Protokolle für `custom_components.handballnet` und gegebenenfalls den Diagnosedownload prüfen.
3. Bei **HTTP 403** den aktuellen Fork-Stand überprüfen: Der Client lädt selbst einen öffentlichen Client-Token aus der Webseite, setzt einen auf diese Requests begrenzten User-Agent und erneuert den Token nach 403 einmalig. Es gibt **kein Tokenfeld**, keine manuell zu kopierenden Cookies und keinen garantierten Schutz vor Sperren.
4. Bei **429** Intervalle vergrößern und wiederholtes manuelles Abfragen vermeiden.
5. Bei leeren oder alten Daten Health-Attribute, Coordinator-Erfolg, Cachezeiten und den gewählten Wettbewerb prüfen. Ein fehlgeschlagener Abruf ist nicht gleichbedeutend mit „keine Spiele“.

[Fehlersuche, Diagnose und Abfrageverhalten](docs/fehlersuche.md) beschreibt Statuscodes, Aktionen, Datenschutz und die bekannten Grenzen genauer.

## Dokumentation und Entwicklung

- [Installation, Umstieg und Rollback](docs/installation-und-umstieg.md)
- [Konfiguration und Saisonwechsel](docs/konfiguration.md)
- [Entitäten, Attribute und Kalender](docs/entitaeten.md)
- [Dashboard-Karten und YAML-Referenz](docs/dashboard-karten.md)
- [Fehlersuche, Diagnose und Caches](docs/fehlersuche.md)
- [Entwicklung und Testgrenzen](docs/entwicklung.md)
- [Prüfstand: Stub-/Node-Regressionen, native HA-Prüfungen und Live-Abnahme getrennt](docs/pruefstand.md)
- [English summary](docs/README.en.md)

Entwicklung mit **Python 3.13 oder neuer**, isolierter virtueller Umgebung und `requirements-test.txt`. Die pytest-Suite verwendet bei fehlendem Home Assistant **HA-Stubs**; sie ersetzt keine Integrationstests in einer echten HA-Instanz, keine Browserprüfung und keine HACS-Umstiegsprüfung. Die Python-Regressionssuite und ergänzende Node-Tests werden lokal ausgeführt; ein erfolgreicher echter API-Smoke betraf ausgewählte Datenpfade. Eine abschließende Testzahl beziehungsweise Abnahme ist stets an den konkret geprüften Commit gebunden. Die vorhandenen GitHub-Workflows führen pytest/Node derzeit nicht aus. Details und reproduzierbare Befehle stehen in der [Entwicklungsdokumentation](docs/entwicklung.md).

## Lizenz und Unterstützung

Sicherheitsmeldungen, Diagnose-Datenschutz und die geerbte Repository-Historie erläutert [SECURITY.md](SECURITY.md). Historische Laufzeit-/Authentifizierungs-/Datenbankdateien wurden aus dem aktuellen Sourcebaum entfernt, bleiben aber möglicherweise in alten Commits und Kopien erhalten. Es gibt keine pauschale Zusage einer geheimnisfreien Git-Historie.

Die [MIT-Lizenz](LICENSE) einschließlich `Copyright (c) 2026 miggi92` bleibt erhalten. Die historische [Änderungshistorie](CHANGELOG.md) enthält weiterhin die ursprünglichen Beiträge und Versionshinweise. Historische Migrationsanweisungen darin ersetzen **nicht** die aktuelle Umstiegsanleitung dieses Forks.

Fehlerberichte, Dokumentationskorrekturen, Regressionstests und Pull Requests sind willkommen: [Beitragen](CONTRIBUTING.md). Bitte Fragen zum Fork im Fork einreichen und nicht automatisch beim Originalprojekt. Es gibt keine garantierte Reaktionszeit. Sponsorhinweise des Originals sind keine Finanzierung oder Supportzusage dieses Forks; hier wird keine solche Verbindung behauptet.
