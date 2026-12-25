# Leitfäden Specification

## Purpose

Die Website präsentiert alle lernOS Leitfäden in einem zentralen Katalog und zeigt deren Reifegrad, Sprachen, Formate und Maintainer.

## Requirements

### Requirement: Leitfaden-Katalog
Der Katalog unter `/leitfaeden/` SHALL die Bereiche "lernOS Core", "lernOS Toolbox", "Leitfäden im Entstehen" und einen CTA zum Erstellen eigener Leitfäden enthalten. Ein separater Bereich "Neu und aktualisiert" entfällt. Die Toolbox MUST alle 18 Leitfäden der bisherigen Übersicht aufführen.

#### Scenario: Katalog öffnen
- **WHEN** `/leitfaeden/` aufgerufen wird
- **THEN** erscheinen alle Leitfäden im Raster ohne horizontales Scrollen und die Karten verlinken direkt auf die jeweilige Leitfadenseite in einem neuen Tab.

### Requirement: Sortierbare Toolbox
Die lernOS Toolbox MUST sich in der Oberfläche nach Alphabet A-Z, letzter Änderung und Bewertung (GitHub-Sterne) sortieren lassen; die Sortierrichtung MUST jeweils auf- oder absteigend wählbar sein. Standardwerte: Alphabet A-Z aufsteigend, letzte Änderung mit neuestem Datum zuerst, Bewertung mit bester Bewertung zuerst. Sprachen MÜSSEN über Checkboxen (de, en, weitere vorhandene) filterbar sein.

#### Scenario: Toolbox sortieren
- **WHEN** eine Sortierkriterium oder die Sortierrichtung geändert wird
- **THEN** ordnet die Seite die Toolbox-Karten entsprechend neu an, ohne die Seite neu zu laden.

### Requirement: Katalogdaten
Die Katalogdaten MUST aus `_data/leitfaeden.yml` stammen. Jeder Eintrag enthält mindestens Titel, Slug, Beschreibung, Cover, Datum, Sprachen, Formate, Status, Tags und Link. Optionale Felder sind `maintainer` (Liste aus `github` und optional `name`) sowie `neu`.

#### Scenario: Maintainer anzeigen
- **WHEN** ein Leitfaden mindestens einen Maintainer eingetragen hat
- **THEN** zeigt die Karte eine Maintainer-Zeile mit Avatar und Namen, verlinkt auf das GitHub-Profil in einem neuen Tab.

#### Scenario: Externe Links
- **WHEN** eine Karte oder ein "Im Fokus"-Eintrag auf eine externe Leitfadenseite zeigt
- **THEN** öffnet der Link ein neues Browserfenster bzw. einen neuen Tab.

### Requirement: Metadaten auf Katalogkarten
Die Katalogkarten MUST als Metadaten das Datum der letzten Änderung im Format `dd.mm.yyyy`, die im Repository verfügbaren Sprachen (`de`, `en`) und die Anzahl der GitHub-Sterne anzeigen, jeweils in einer eigenen Zeile mit den Labels "Stand: ...", "Sprachen: ..." und "Bewertung: ...". Einzelne Ausgabeformate (HTML, PDF, DOCX, EPUB, MD) und der Konformitätsstatus dürfen auf den Karten nicht erscheinen.

#### Scenario: Karte anzeigen
- **WHEN** eine Leitfaden-Karte im Katalog gerendert wird
- **THEN** zeigt sie Stand, Sprachen und GitHub-Sterne, aber keine Formate und keinen Konformitätsstatus.

### Requirement: Metadatenquelle
`scripts/build_guides.py` MUST die Metadaten (letzter Commit, Verzeichnisse `de`/`en`, GitHub-Sterne) über die GitHub-API aus den verlinkten `cogneon/lernos-*`-Repositories holen und in `_data/leitfaeden_meta.yml` schreiben. Bei API-Fehlern MUST auf vorhandene Werte zurückgefallen werden, ohne den Build abzubrechen.

#### Scenario: Metadaten aktualisieren
- **WHEN** der Build läuft
- **THEN** werden die Kartenmetadaten aus den aktuellen GitHub-Repositories erzeugt.

### Requirement: Konformität und Zwischenstufen
Leitfäden SHALL einen Status `konform`, `teilweise` oder `offen` führen können. Zwischenstufen MUST erlaubt sein; ein nicht vollständig konformer Leitfaden darf nicht an der Veröffentlichung gehindert werden. Die Konformitätsübersicht MUST auf einer eigenen Seite unter `/leitfaeden/konformitaet/` erscheinen und nicht in den Katalogkarten. Die Anzeige basiert langfristig auf einem maschinenlesbaren Konformitätsbericht aus den Leitfaden-Repos.

#### Scenario: Teilweise konform
- **WHEN** ein Leitfaden nur einen Teil der Kriterien erfüllt
- **THEN** erscheint er auf der Konformitätsseite mit Status "teilweise konform" und bleibt im Katalog vollständig verlinkt.

### Requirement: Metadaten
Leitfaden-Metadaten MUST `title`, `subtitle`, `description`, `cover`, `published`, `updated`, `languages`, `formats`, `tags`, `team` und `conformity` abbilden können. Dauer in Wochen und Aufwand pro Woche sind keine Pflichtfelder; als Standard gilt maximal 2 Stunden pro Kata.

#### Scenario: Cover
- **WHEN** ein Leitfaden ein Cover im 16:9-Format besitzt
- **THEN** wird es in der Karte angezeigt; manuell erstellte und per Prompt generierte Cover sind gleichermaßen gültig.

### Requirement: Erstellung neuer Leitfäden
Die Website MUST auf den Template-Leitfaden und den Prozess zur Erstellung neuer Leitfäden verweisen. Sie darf keine eigenen Detail-Landingpages pro Leitfaden im Website-Repo pflegen; Details stehen im Leitfaden-Repo.

#### Scenario: Neuen Leitfaden starten
- **WHEN** der CTA "Leitfaden erstellen" gewählt wird
- **THEN** gelangt man zu den Anleitungen und Vorlagen im Template-Repo.
