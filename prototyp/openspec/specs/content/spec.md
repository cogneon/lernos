# Blog, Podcast, Community und Präsentationen Specification

## Purpose

Die Website bündelt redaktionelle Inhalte und Community-Angebote: Blog, Podcast, Community-Landingpage und Slidev-Präsentationen.

## Requirements

### Requirement: Blog-Übersicht
Die Blog-Übersicht unter `/blog/` SHALL die neuesten Beiträge als Kartenraster mit Bild (16:9), Datum, Kategorie, Titel und Anriss anzeigen. Auf breiten Bildschirmen MUST drei Karten nebeneinander stehen. Darunter MUST ein Archiv nach Jahren erscheinen. Der Abo-Hinweis mit RSS, Newsletter, Mastodon, Podcast und CONNECT MUST oben stehen.

#### Scenario: Blog öffnen
- **WHEN** `/blog/` geöffnet wird
- **THEN** erscheinen die neuesten Beiträge als Karten und alle Archivjahre sind aufklappbar.

### Requirement: Blogdaten und RSS
`scripts/build_blog.py` MUST aus `docs/blog/posts/*.md` die Daten für Startseite (`_data/blog_aktuell.yml`), Blog-Karten (`overrides/partials/blog-daten.html`) und den RSS-Feed (`docs/feed.xml`) erzeugen. Die Startseite MUST die letzten fünf Beiträge mit korrekten Links anzeigen.

#### Scenario: Neuer Blogbeitrag
- **WHEN** ein neuer Beitrag in `docs/blog/posts/` liegt und das Build-Skript läuft
- **THEN** erscheint er in Blog-Übersicht, RSS-Feed und ggf. unter den letzten fünf Beiträgen der Startseite.

### Requirement: Blog-Autoren und Veröffentlichung
Autor:innen MUST in `docs/blog/.authors.yml` gepflegt werden. Neue Beiträge MUST über Pull Request auf den geschützten `main`-Branch gelangen. Die Blogsprache ist zunächst Deutsch.

#### Scenario: Autor ergänzen
- **WHEN** eine neue Person in `.authors.yml` eingetragen wird
- **THEN** kann sie als Autorin oder Autor eines Blogbeitrags erscheinen.

### Requirement: Podcast
Die Startseite MUST den Abschnitt "lernOS on Air" mit den neuesten fünf Folgen aus dem Feed `https://podcasts.cogneon.io/@loa/feed.xml` anzeigen. `scripts/build_podcast.py` MUST den Feed bei jedem Build abrufen und `overrides/partials/podcast-daten.html` erzeugen. Der Abschnitt MUST das Bild `assets/images/podcast-aufnahme.jpg`, Folgentitel, Datum, Dauer, Abo-Plattformen und einen Link zur Landingpage `https://podcasts.cogneon.io/@loa` enthalten.

#### Scenario: Neue Podcast-Folge
- **WHEN** der Podcast-Feed eine neue Folge enthält und die Website neu gebaut wird
- **THEN** erscheint die neue Folge automatisch unter den neuesten fünf Episoden.

#### Scenario: Feed nicht erreichbar
- **WHEN** der Podcast-Feed beim Build nicht abgerufen werden kann
- **THEN** bleibt der zuletzt gespeicherte Stand erhalten und der Build bricht nicht ab.

### Requirement: Community-Landingpage
Unter `/community/` MUST eine Landingpage mit Beschreibung der Community, dem Hinweis auf über 1.000 Profile auf CONNECT, CONNECT-CTA und Abschnitten zur lernOS Convention und zum lernOS Meetup existieren. Die Meetup-Landingpage liegt unter `/community/lernos-meetup/`.

#### Scenario: Community entdecken
- **WHEN** `/community/` geöffnet wird
- **THEN** führen klare Links zu CONNECT, zur lernOS Convention (`/loscon/`) und zum lernOS Meetup.

### Requirement: Slidev-Präsentationen
Die Präsentationen MUST als Slidev-Markdown unter `slides/de/slides.md` und `slides/en/slides.md` gepflegt werden. Der Build MUST daraus `/de-slides/` und `/en-slides/` erzeugen und mit Hash-Routing (`--router-mode hash`) arbeiten, damit ein Reload auf einer Folie keinen 404 erzeugt. Inhalt und Format MUST der bisherigen Präsentation entsprechen: dunkles Night-Theme, Titel und Bilder horizontal zentriert, Inhalte vertikal zentriert, Bilder auf max. 42 % Höhe begrenzt (Sonderfälle 38 %), Aufzählungen linksbündig, Zitatfolie als Blockquote und die "KEEP CALM & LEARN ON"-Folie mit orangem Hintergrund und weißer zweizeiliger Schrift.

#### Scenario: Präsentation bauen
- **WHEN** `npm run build` im Ordner `slides/` ausgeführt wird
- **THEN** entstehen die statischen Präsentationen für Deutsch und Englisch ohne leere oder fehlerhafte Folien.

#### Scenario: Logo und Titelfolie
- **WHEN** die Präsentation geöffnet wird
- **THEN** nimmt das Logo auf Folie 1 50 % der Folienbreite ein und die Abschlussfolie zeigt "KEEP CALM & LEARN ON" auf orangem Grund.
