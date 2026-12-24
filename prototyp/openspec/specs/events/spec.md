# Events und lernOS Convention Specification

## Purpose

Termine der lernOS Community werden aus Markdown-Quellen erzeugt und als Webseiten, Kategorien und ICS-Feed bereitgestellt. Die lernOS Convention erhält zusätzlich eine Kampagnen-Landingpage und ein Archiv.

## Requirements

### Requirement: Terminquellen
Termine MUST als Markdown in `docs/event/*.md` oder `docs/events/*.md` (außer `index.md`) liegen und mindestens `title`, `beginn`, `ende`, `kategorien` enthalten. Optionale Felder sind `ort` (`name`, `adresse`), `online`, `kosten`, `anmeldung`, `save_the_date`, `bild`, `bild_alt` und `landing`.

#### Scenario: Termin anlegen
- **WHEN** ein neuer Termin als Markdown angelegt und `scripts/build_events.py` ausgeführt wird
- **THEN** entstehen Terminseite, Kategorieseiten, Terminübersicht, Datenpartial und ICS-Eintrag automatisch.

### Requirement: Terminübersicht und Kategorien
Unter `/events/` MUST eine Übersicht kommender und vergangener Termine erscheinen. Für jede Kategorie MUST eine Seite unter `/events/kategorie/<slug>/` erzeugt werden. Terminkarten in der Übersicht nutzen kompakte 16:9-Vorschaubilder (110 px mobil, 160 px Desktop) oder Datumskacheln.

#### Scenario: Meetup-Übersicht
- **WHEN** `/events/` geöffnet wird
- **THEN** erscheinen die kommenden Termine mit Datum, Uhrzeit, Ort und direktem Link; vergangene Termine stehen aufklappbar im Archiv.

### Requirement: ICS-Feed
`scripts/build_events.py` MUST `/events/lernos.ics` mit allen Terminen in Europe/Berlin erzeugen. Der Feed MUST stabile UIDs, URLs, Kategorien, Zeitzonen und bei "Save the Date" den Status TENTATIVE enthalten.

#### Scenario: Kalender abonnieren
- **WHEN** `/events/lernos.ics` abgerufen wird
- **THEN** ist die Datei ein gültiger VCALENDAR-Feed mit den aktuellen Terminen.

### Requirement: Terminseite
Jede Terminseite MUST Datum, Ort, Anmeldung (falls vorhanden), Beschreibung und schema.org-Eventdaten enthalten. Ein optionales Eventbild MUST im Kopfbereich rechts im Verhältnis 2/3 Text zu 1/3 Bild im 16:9-Format erscheinen.

#### Scenario: Termin mit Bild
- **WHEN** ein Termin ein `bild` im Frontmatter besitzt
- **THEN** wird es auf der Terminseite rechts neben den Eckdaten angezeigt und in der Übersicht als kompaktes Vorschaubild verwendet.

### Requirement: lernOS Meetup
Das lernOS Meetup MUST regelmäßig von 16:00 bis 17:30 Uhr stattfinden. Termine werden als eigene Termine geführt; Januar 2027 ist ausgenommen, Februar und März 2027 sind angelegt. Die Landingpage `/community/lernos-meetup/` zeigt die nächsten Meetups aus den Termindaten.

#### Scenario: Nächste Meetups
- **WHEN** `/community/lernos-meetup/` geöffnet wird
- **THEN** erscheinen die kommenden Meetup-Termine mit Datum, Uhrzeit und Link zur Terminseite.

### Requirement: lernOS Convention
Die lernOS Convention 2027 findet am 15.-16. Juni 2027 statt. Der Kalendereintrag MUST unter `/events/loscon27/` liegen. Die Kampagnenseite unter `/loscon/` MUST Hero, Jahresthema, Countdown, wichtige Termine, CTA und Kalenderlink enthalten. Vergangene Jahrgänge MUST im Archiv unter `/loscon/archiv/` mit Links zu Landingpage und Wiki-Dokumentation erreichbar sein.

#### Scenario: Convention-Seite
- **WHEN** `/loscon/` geöffnet wird
- **THEN** zeigt die Seite den Countdown bis zum 15. Juni 2027, das Datum, den Ort, die wichtigsten Termine und den Link zur Anmeldung bzw. zum Kalendereintrag.

#### Scenario: Archiv
- **WHEN** `/loscon/archiv/` geöffnet wird
- **THEN** sind die Jahrgänge mit Thema, optionaler Landingpage und Link zur Wiki-Dokumentation aufgeführt.

### Requirement: Startseite und Ankündigung
Die Startseite MUST die nächsten drei konkreten Termine aus den Termindaten anzeigen, nicht nur einen Link auf die Übersichtsseite. Die Ankündigungsleiste MUST die lernOS Convention mit den korrekten Daten bewerben können.

#### Scenario: Termine auf Startseite
- **WHEN** die Startseite geladen wird
- **THEN** stehen dort die nächsten kommenden Termine mit Datum, Uhrzeit, Ort und Link zur Terminseite.
