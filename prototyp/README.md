# lernOS-Website Prototyp (Zensical)

Lokaler Prototyp für die Überarbeitung von lernos.org.

## Ansehen

```bash
cd /Users/simondueckert/Documents/GitHub/lernos/prototyp
zensical serve
```

Danach im Browser öffnen: http://localhost:8000

## Was im Prototyp steckt

- Startseite mit Hero, Circle-of-Five-Animation, Zielgruppen-Karten, „Im Fokus“, Video, Aktuelles und Community-CTA
- Ankündigungsleiste aus `_data/ankuendigungen.yml`
- Leitfaden-Katalog mit den Bereichen lernOS Core und lernOS Toolbox auf Basis von `_data/leitfaeden.yml`; Karten verlinken direkt auf die Leitfäden
- Bestehende Seiten und Blogbeiträge aus `de/src` übernommen
- Zensical-Blog mit Autorenprofil
- Matomo-Einbindung (Site-ID 5, cookielos, nur auf lernos.org aktiv)
- Entwurf für Mastodon-Kommentare als Platzhalter

## Struktur

- `zensical.toml` – Zensical-Konfiguration
- `docs/` – Inhalte, Blog, Bilder und Assets
- `_data/` – Ankündigungen, „Im Fokus“, Leitfäden, Aktuelles
- `overrides/` – eigene Templates für Startseite, Katalog, Leitfadendetail und Header
- `docs/assets/stylesheets/lernos.css` – Design
- `docs/assets/javascripts/hero.js` – Animation der Learning Circles

## Hinweise

- Der Prototyp liegt auf dem Branch `zensical-prototyp` und verändert die bestehende MkDocs-Seite nicht.
- Die Leitfäden im Katalog verlinken direkt auf die bestehenden Webversionen; es gibt keine eigenen Landingpages.
- Covers sind Platzhalter-SVGs; später kommen generierte oder manuelle Cover (16:9).

## Termine und Kalender

Termine stehen als Markdown in `docs/event/*.md`. Aus ihnen erzeugt `scripts/build_events.py`:

- `docs/events/kategorie/*.md` – Kategorieseiten (z. B. lernOS Meetup, lernOS Convention, Community)
- `docs/events/lernos.ics` – abonnierbarer Kalender-Feed
- `overrides/partials/termine-daten.html` – Daten für Übersicht und Terminseiten

Nach Änderungen an Terminen:

```bash
python3 scripts/build_events.py
zensical serve
```

## Aktuelle Blogbeiträge

Die Startseite zeigt automatisch die letzten fünf Beiträge. Nach neuen Beiträgen:

```bash
python3 scripts/build_blog.py
```

## Hero-Animation anpassen

In `docs/assets/javascripts/hero.js` stehen oben im Objekt `CONFIG` die Stellschrauben:

- `circlesDesktop` / `circlesMobile`: Anzahl der Gruppen
- `soloPeopleDesktop` / `soloPeopleMobile`: Einzelpersonen ohne Circle
- `moveSpeed` / `rotationSpeed`: Tempo

Einfach Werte ändern und `zensical serve` neu laden.

## Podcast

Der Abschnitt „lernOS on Air“ auf der Startseite wird aus dem Podcast-Feed erzeugt:

```bash
python3 scripts/build_podcast.py
```

Konfiguration in `inhalte/podcast.yml` (Feed, Titel, Text, Anzahl, Plattformen).

## Präsentation (Slidev)

Die Folien-Quellen liegen unter `slides/de/slides.md` und `slides/en/slides.md`.
Bauen und veröffentlichen:

```bash
cd slides
npm ci
npm run build
```

Das erzeugt `docs/de-slides/` und `docs/en-slides/`; danach `zensical build` bzw. `zensical serve` ausführen. Die Workflows bauen die Folien automatisch mit.

## Spezifikation und offene Punkte

- `AGENTS.md` – Einstieg für Menschen und KI-Agenten
- `openspec/project.md` – aktueller Stand, offene Punkte und Ideen
- `openspec/specs/` – verbindliche Spezifikationen (Website, Leitfäden, Events, Inhalte, Chatbot, Betrieb)

Nach Verhaltensänderungen zuerst die passende Spezifikation aktualisieren, dann implementieren.

## Leitfaden-Metadaten

`python3 scripts/build_guides.py` holt letzte Änderung, Sprachen und GitHub-Sterne der Leitfaden-Repos nach `_data/leitfaeden_meta.yml`. Die Konformitätsübersicht liegt unter `/leitfaeden/konformitaet/`.
