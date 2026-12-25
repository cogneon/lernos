# Website Specification

## Purpose

Die lernOS-Website ist die zentrale Einstiegsseite für Lernende, Leitfaden-Teams und Organisationen. Sie wird mit Zensical statisch gebaut und später zweisprachig verfügbar sein.

## Requirements

### Requirement: Hauptnavigation
Das System SHALL eine Hauptnavigation mit den Bereichen Lernen, Leitfäden, Community, Für Organisationen, lernOS Convention und Blog anzeigen. Der Kopfbereich zeigt nur das lernOS-Logo und einen Button "Leitfaden finden".

#### Scenario: Navigation aufrufen
- **WHEN** eine Seite geladen wird
- **THEN** sind alle Hauptbereiche über die Kopfzeile erreichbar und der aktive Bereich ist hervorgehoben.

### Requirement: Startseite
Die Startseite SHALL Hero, "Über lernOS"-Block, Zielgruppen-Karten, "Im Fokus", "Kurz erklärt", Termine, Blog, Podcast, Fediverse und Community-CTA enthalten. Der "Über lernOS"-Block nutzt eine 2/3-zu-1/3-Aufteilung mit Text links und dem quadratischen Bild `lernos_in_a_nutshell.png` rechts.

#### Scenario: Startseite laden
- **WHEN** lernos.org geöffnet wird
- **THEN** füllt der Hero den sichtbaren Bereich unter Ankündigungsleiste und Header aus und alle Blöcke sind ohne weißen Zwischenstreifen erreichbar.

#### Scenario: "Über lernOS" lesen
- **WHEN** der Block "Über lernOS" sichtbar ist
- **THEN** stehen Überschrift, der erklärende Text, die Buttons "lernOS Präsentation" und "Quick Start Guide" sowie das Bild auf Desktop im Verhältnis 2/3 zu 1/3.

### Requirement: Hero-Animation
Der Hero SHALL eine dezente Canvas-Animation mit Lerngruppen aus 2, 4 oder 5 Personen und Einzelpersonen zeigen. Die Gruppen dürfen sich auflösen und neu bilden, aber nie mehr als 5 Mitglieder haben. Anzahl und Tempo MUST in `docs/assets/javascripts/hero.js` im Objekt `CONFIG` konfigurierbar sein. Die Animation MUST pausierbar sein und `prefers-reduced-motion` respektieren.

#### Scenario: Animation anhalten
- **WHEN** die Pause-Schaltfläche aktiviert wird
- **THEN** stoppt die Bewegung und die Schaltfläche zeigt den Wiedergabezustand.

### Requirement: Ankündigungen und Im Fokus
Ankündigungsleiste und der Startseitenblock "Im Fokus" MUST datengetrieben aus `_data/ankuendigungen.yml` und `_data/im_fokus.yml` geladen werden. Die Ankündigungsleiste MUST schließbar und auf Mobil kompakt sein.

#### Scenario: Ankündigung anzeigen
- **WHEN** ein Eintrag in `_data/ankuendigungen.yml` aktiv ist
- **THEN** erscheint er als schmale, vollbreite Leiste mit schließbarem X.

### Requirement: Gestaltung und Barrierefreiheit
Die Website SHALL die lernOS-Marke mit Orange weiterführen, neutrale Grautöne statt Blau verwenden und Dark/Light-Modus unterstützen. Inhalte MUST per Tastatur erreichbar sein; dekorative Animationen sind `aria-hidden` und bei reduzierter Bewegung statisch.

#### Scenario: Dark Mode
- **WHEN** das System dunkles Design bevorzugt
- **THEN** wechseln Hintergründe, Karten und Texte in eine dunkle, kontrastreiche Darstellung.

### Requirement: Datenschutz und Tracking
Matomo MUST cookielos mit Site-ID 5 eingebunden werden und nur auf `lernos.org` bzw. `www.lernos.org` zählen. Das Mastodon-Profil MUST über `<link rel="me" href="https://mastodon.social/@lernos">` verifizierbar sein. Der Footer darf keinen "Made with Zensical"-Hinweis enthalten.

#### Scenario: Tracking lokal
- **WHEN** die Website lokal unter localhost geöffnet wird
- **THEN** wird kein Matomo-Tracking ausgeführt.


### Requirement: Fehlerseite
Die Website MUST eine eigene 404-Seite mit freundlichem Text, Suche, Links zu Startseite, Blog, Termine, Leitfäden und Community sowie der Erdmännchen-Grafik `assets/images/meerkat-404.png` bereitstellen.

#### Scenario: Unbekannte Adresse
- **WHEN** eine nicht vorhandene URL geöffnet wird
- **THEN** erscheint die 404-Seite mit Text, Grafik und Weiterverlinkungen.
