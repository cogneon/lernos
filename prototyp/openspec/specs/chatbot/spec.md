# Suri Chatbot Specification

## Purpose

Die Website bietet mit "Suri" einen KI-Assistenten für Fragen zu lernOS, der datenschutzfreundlich erst nach Zustimmung geladen wird.

## Requirements

### Requirement: Suri-Launcher
Unten rechts MUST ein runder Suri-Button mit weißem Hintergrund ohne orangefarbene Füllung erscheinen. Ein Klick MUST zunächst einen Hinweis mit "Chat starten" und "Abbrechen" öffnen. Externe Skripte und Styles von jsDelivr dürfen erst nach "Chat starten" geladen werden.

#### Scenario: Chat öffnen
- **WHEN** der Suri-Button geklickt und "Chat starten" bestätigt wird
- **THEN** wird `@n8n/chat` geladen und das Chatfenster über den bestehenden n8n-Webhook geöffnet.

#### Scenario: Abbrechen
- **WHEN** im Hinweis "Abbrechen" gewählt wird
- **THEN** werden keine externen Chat-Ressourcen geladen.

### Requirement: Chat-Einstellungen
Der Chat MUST das bestehende n8n-Widget mit deutschem UI, Titel "Ich bin Suri 👋", Untertitel "Dein interaktiver lernOS Assistent", orangefarbenem Header und Suri-Icon verwenden. Die Einstellung `loadPreviousSession` MUST aktiviert sein.

#### Scenario: Chat-Design
- **WHEN** das Chatfenster geöffnet ist
- **THEN** erscheinen Header und Buttons im lernOS-Orange und der Chat-Button zeigt das Suri-Icon.

### Requirement: Sitzungserhalt
Nach der ersten Zustimmung in einer Browser-Sitzung MUST Suri bei einem Seitenwechsel automatisch neu geladen und wieder geöffnet werden. Die n8n-Sitzungs-ID bleibt im Browser gespeichert. Die tatsächliche Historie MUST der n8n-Workflow über `loadPreviousSession` und persistentes Memory bereitstellen.

#### Scenario: Seitenwechsel
- **WHEN** der Chat gestartet wurde und auf eine andere Seite innerhalb von lernos.org gewechselt wird
- **THEN** öffnet sich Suri auf der neuen Seite erneut und lädt die bisherige Konversation, sofern der n8n-Workflow dies unterstützt.

### Requirement: Fehlerbehandlung
Kann das Chat-Widget nicht geladen werden, MUST der Launcher sichtbar bleiben und eine verständliche Fehlermeldung erscheinen. Backend-Fehler des n8n-Workflows werden nicht im Website-Code behoben, sondern im n8n/Open-WebUI-Betrieb.

#### Scenario: Ladefehler
- **WHEN** das Chat-Skript nicht geladen werden kann
- **THEN** erscheint "Der Chat konnte nicht geladen werden. Bitte versuche es später erneut."
