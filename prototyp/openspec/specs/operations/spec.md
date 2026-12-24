# Betrieb und Qualitätssicherung Specification

## Purpose

Build, Prüfung, Veröffentlichung und Zusammenarbeit folgen dem gleichen Mechanismus wie bei cogneon-de, damit die Pflege der lernOS-Website konsistent und nachvollziehbar ist.

## Requirements

### Requirement: Build-Workflow
Es MUST einen GitHub-Actions-Workflow `Build` geben, der bei Pull Requests und Pushes auf `main` läuft. Er MUST Tests, Termin-, Blog- und Podcast-Erzeugung, den Slidev-Build, `zensical build` und die interne Linkprüfung ausführen und die Prüfberichte als Artefakt ablegen.

#### Scenario: Pull Request
- **WHEN** ein Pull Request gegen `main` geöffnet oder aktualisiert wird
- **THEN** läuft `Build` und der Status-Check `build` meldet Erfolg oder Fehler.

### Requirement: Veröffentlichen
Der Workflow `Veröffentlichen` MUST bei Push auf `main`, zeitgesteuert und manuell laufen und die gebaute Website über GitHub Actions Pages veröffentlichen. Voraussetzung ist die Pages-Quelle "GitHub Actions". Bis zum Relaunch bleibt die Pages-Quelle `main / docs`.

#### Scenario: Merge auf main
- **WHEN** ein Pull Request nach `main` gemergt wird
- **THEN** baut und veröffentlicht der Workflow die Website, sofern Pages auf GitHub Actions umgestellt ist.

### Requirement: Linkprüfung
Der Workflow `Linkprüfung` MUST wöchentlich und manuell alle internen und externen Links prüfen und ein einzelnes offenes Issue "Linkprüfung" erstellen oder aktualisieren. Der Bericht MUST als Checkliste die defekten Links mit Quellseiten und Gründen enthalten. Das Issue MUST bei jedem Lauf überschrieben und auf 60.000 Zeichen begrenzt werden.

#### Scenario: Defekte Links
- **WHEN** die Linkprüfung defekte Links findet
- **THEN** werden sie im Issue "Linkprüfung" mit Quelle und Fehlergrund aufgeführt, ohne ein neues Issue anzulegen.

### Requirement: Branch-Schutz
Der Branch `main` MUST durch ein aktives Ruleset geschützt sein: Pull Request erforderlich, Status-Check `build` erforderlich, Force-Push und Löschen blockiert. Direkte Pushes auf `main` sind nicht erlaubt.

#### Scenario: Direkter Push
- **WHEN** versucht wird, direkt auf `main` zu pushen
- **THEN** wird der Push abgelehnt.

### Requirement: Qualitätssicherung
Im Ordner `prototyp/` MUST Pytest-Tests für Termine/ICS, Blogdaten/RSS, Leitfäden/Navigation und Linkprüfung laufen. Interne defekte Links MUST im Build-Bericht erscheinen; der Build MUST bei `--report-only` nicht abbrechen.

#### Scenario: Tests lokal
- **WHEN** `python3 -m pytest -q tests` im Prototyp-Ordner ausgeführt wird
- **THEN** laufen alle Tests erfolgreich.

### Requirement: Agenten-Kompatibilität
Das Repository MUST eine `AGENTS.md` als Einstiegsdatei enthalten; Festlegungen liegen im OpenSpec-Format unter `openspec/`. Änderungen am Verhalten MUST zuerst in der Spezifikation dokumentiert werden.

#### Scenario: Neuer Agent
- **WHEN** ein KI-Agent das Repository öffnet
- **THEN** findet er in `AGENTS.md` die Grundregeln und Befehle sowie in `openspec/project.md` den aktuellen Stand und offene Punkte.
