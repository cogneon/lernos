# lernOS Website - Projektstand

Stand: 24.12.2026, Prototyp auf Branch `zensical-prototyp` (Draft PR #47).

## Ziel

Die Website lernos.org wird von MkDocs auf Zensical umgestellt, inhaltlich und gestalterisch überarbeitet und mit Leitfäden, Events, Blog, Podcast, Präsentationen und KI-Assistent zu einer integrierten Plattform verbunden. Primäre Zielgruppe sind Lernende; hinzu kommen Leitfaden-Teams und Organisationen.

## Technische Basis

- Zensical 0.1.1, Projekt im Ordner `prototyp/` (später Umzug an die Repo-Wurzel)
- Statische Website, Inhalte in Markdown, eigene Templates unter `overrides/`
- Python-Skripte erzeugen Termine, Blogdaten, RSS und Podcastdaten
- Slidev erzeugt die Präsentationen unter `/de-slides/` und `/en-slides/`
- GitHub Actions: `Build`, `Veröffentlichen`, `Linkprüfung`
- Branch `main` ist durch Ruleset `Protect main` geschützt (PR + Status-Check `build`)
- Live-Seite läuft bis zum Relaunch weiter auf GitHub Pages aus `main / docs`

## Leitplanken

- Marke lernOS mit Orange bleibt; Blau wird nicht verwendet, Hintergründe sind neutral grau.
- Leitfäden werden nicht durch eine starre Konformitätsstufe blockiert; Zwischenstufen sind erlaubt.
- Website-Seiten werden nach Freigabe zweisprachig (Deutsch/Englisch); Leitfäden bleiben deutsch-first mit optionaler englischer Fassung.
- Neue Blogs nur per Pull Request; `main` geschützt.
- Chatbot und Tracking datenschutzfreundlich: Matomo ohne Cookies (Site-ID 5), Chat erst nach ausdrücklicher Bestätigung.

## Aktueller Stand des Prototyps

- Startseite mit Hero-Animation, "Über lernOS"-Block, Zielgruppen-Karten, "Im Fokus", Video, Terminen, Blog, Podcast, Mastowall und Community-CTA
- Leitfaden-Katalog mit Core, Toolbox (18 Leitfäden), "Im Entstehen" und Maintainer-Links
- Community-Landingpage `/community/` und Meetup-Landingpage `/community/lernos-meetup/`
- Events unter `/events/`, Kategorieseiten, ICS-Feed, Event-Detailseiten mit 16:9-Bild
- lernOS Convention: `/events/loscon27/`, `/loscon/`, `/loscon/archiv/`, `/loscon/26/`, `/loscon/25/`
- Blog im Kartenraster, Archiv, RSS-Feed, Abo-Hinweis
- Podcast "lernOS on Air" mit den neuesten 5 Folgen aus dem Feed
- Slidev-Präsentationen Deutsch/Englisch im dunklen Night-Theme
- Suri-Chatbot (n8n/Open WebUI) mit Klick-zum-Laden und Sitzungserhalt
- Tests, Linkprüfung und drei Workflows nach cogneon-de-Vorbild

## Offene Punkte vor dem Relaunch

### Technik und Betrieb
- Prototyp von `prototyp/` an die Repo-Wurzel verschieben und Workflows ohne `working-directory` anpassen
- GitHub Pages von `main / docs` auf GitHub Actions umstellen, erst wenn der Merge freigegeben ist
- URL-Check und Redirect-Matrix für alle alten lernos.org-Adressen aufbauen
- Englische Website-Fassung aller Seiten umsetzen und mit `/en-slides/` verbinden
- Impressum und Datenschutzerklärung anpassen (Matomo, Mastodon-Kommentare, n8n-Chat, Externe Dienste)
- Linkprüfung: bekannte externe Ausnahmen und wöchentliches Issue final prüfen
- Matomo-Dashboard mit Site-ID 5 und Erfolgs-/Konversionszielen aufbauen

### Inhalte und Redaktion
- Alle Altseiten, Bilder und Blogbeiträge gegen den Prototyp abgleichen; nichts verlieren
- Historische loscon-Landingpages vollständig ins Archiv übernehmen
- Guide-Katalog: echte Metadaten, Konformitätsstatus und Maintainer aus den Leitfaden-Repos einspeisen
- Blog-Autoren `.authors.yml` erweitern und Redaktionsprozess dokumentieren
- Öffentliche Präsentation: Folieninhalte mit dem Team abstimmen und laufend pflegen

### Chatbot und Community
- n8n-Workflow reparieren: OpenRouter-API-Key prüfen und `Error in Workflow` beheben
- Persistente Chat-Historie in n8n/Open WebUI sicherstellen (`loadPreviousSession` + Memory)
- Mastodon-Kommentare im Prototyp umsetzen (Klick-zum-Laden, Zuordnung per `inhalte/kommentare.yml`)
- Mastodon-Posting nach Merge mit Freigabe-Prozess und Secrets automatisieren
- Optional: `llms.txt` und `llms-full.txt` erzeugen und als Chat-Wissensquelle nutzen

### Leitfäden und Standard
- Core-v2-Spezifikation im Template-Repo finalisieren (`AGENTS.md`, `docs/spec`, OpenSpec, Entscheidungsdatei)
- Template-Leitfaden überarbeiten und Standard-`index.md`/Metadaten festlegen
- Zentrale Python-Produktionskette mit Zensical, Offline-Betrieb und Release-Assets bauen
- Pilot `lernOS KI Leitfaden` durchgängig auf v2 bringen
- Konformitätsprüfung und automatische Katalogdaten aus den Leitfaden-Repos anbinden

## Ideen

- Cover-Generierung für Leitfäden per Standard-Prompt und Auswahl durch das Team
- `Im Fokus` und Ankündigungsleiste auch für Social-Media-Vorschläge mitlesen
- Automatische Vorschau-Deployments für Pull Requests
- Weitere Website-Sprachen und Übersetzungs-Workflow mit Review-Status
- Konversionsziele für Anmeldungen zur loscon und Newsletter messen
