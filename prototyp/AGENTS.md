# AGENTS.md - lernOS Website

Gültig für den Zensical-Prototyp der lernOS-Website in diesem Ordner.

## Grundregeln

- Sprache: Deutsch, Anrede "du", sachlich und knapp.
- Spezifikationen liegen unter `openspec/specs/`; Projektstatus, offene Punkte und Ideen unter `openspec/project.md`.
- Verhalten zuerst in der Spezifikation ändern, dann implementieren. Bei Widersprüchen gilt die Spezifikation; Abweichungen sofort dokumentieren.
- Bestehende Inhalte nicht löschen. Alte URLs und Inhalte nur mit Redirect/Archiv umziehen.
- Keine Secrets oder Zugangsdaten im Repository. GitHub-Secrets nur in den Repository-Einstellungen.
- Keine direkten Pushes auf `main`; Änderungen über Branch und Pull Request.

## Befehle (im Ordner `prototyp/`)

```bash
python3 scripts/build_events.py
python3 scripts/build_blog.py
python3 scripts/build_podcast.py
cd slides && npm ci && npm run build && cd ..
zensical build
python3 scripts/check_links.py --report-only
python3 -m pytest -q tests
zensical serve
```

## Wo was liegt

| Pfad | Inhalt |
|---|---|
| `docs/` | Inhalte, Seiten, Assets |
| `_data/` | Leitfäden, Im Fokus, Ankündigungen, Blogdaten |
| `inhalte/` | Konfiguration Podcast, Terminkategorien |
| `overrides/` | Zensical-Templates und Partials |
| `scripts/` | Build- und Prüfskripte |
| `slides/` | Slidev-Quellen Deutsch/Englisch |
| `tests/` | Pytest-Tests |
| `openspec/` | Spezifikation, offene Punkte, Ideen |

## Agenten-Kompatibilität

Die Website soll mit mehreren KI-Agenten bearbeitbar sein. `AGENTS.md` ist die Einstiegsdatei; andere Tool-Dateien verweisen nur hierher. OpenSpec ist das Format für dauerhafte Festlegungen.
