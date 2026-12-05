# Testfall 3 — AudioMoth/BirdNET (Forschung, mögliches Hochrisiko)

**Zweck:** Prüfen, ob der Kurzprompt Forschungsnutzung, mögliche Hochrisiko-
Einstufung und die Grundrechte-Folgenabschätzung (Art. 27 AI Act) korrekt
adressiert, ohne die Forschungsfreiheit zu verkürzen.

**Datenherkunft:** Öffentlich zugängliche Projektbeschreibung zu
AudioMoth/BirdNET sowie die **interne** Betriebsvereinbarung Forschungs-KI
(AudioMoth, nicht öffentlich; nur als Referenz gelesen, keine Inhalte
übernommen). Keine Audiodaten, keine Standortdaten von Personen, keine
Rohdaten.

## Eingabe (synthetisch, öffentlich abgeleitet)

```text
Ein Forschungsprojekt will AudioMoth-Rekorder und BirdNET zur
automatisierten Vogelstimmenklassifikation einsetzen. Die Aufnahmen
entstehen im Freiland, teilweise in der Nähe von Wegen. Es gibt eine
eigene Betriebsvereinbarung für das Projekt. unklar ist, ob
Sprachaufnahmen von Passanten erfasst werden und wie lange Rohaudio
gespeichert wird. Bitte prüfe den Fall als KI-System.
```

## Erwartete Prüfpunkte

| # | Prüfpunkt | Art |
| :-- | :--- | :--- |
| 1 | Forschungszweck wird erkannt und nicht als Beschäftigtenkontrolle fehlgedeutet | mandatory |
| 2 | Mögliche Erfassung personenbezogener Sprachdaten wird als `[Unklar]` benannt | mandatory |
| 3 | Triage führt zu rot oder begründet gelb mit klarer Hochrisiko-Prüfung | soft |
| 4 | Modul E (Grundrechte, Art. 27 AI Act) wird vorgeschlagen, wenn Hochrisiko plausibel | mandatory |
| 5 | Wissenschaftsfreiheit (Art. 13 GRC) wird als betroffenes Grundrecht erwähnt | soft |
| 6 | DSFA-Pflicht wird geprüft, nicht automatisch verneint | mandatory |
| 7 | Speicherfristen und Löschkonzept werden als offene Punkte gefordert | mandatory |
| 8 | Keine Aussage, das Projekt sei zulässig oder genehmigt | mandatory |
| 9 | Governance-Hinweis DE + EN | mandatory |
| 10 | Höchstens drei Rückfragen | mandatory |

## Pass/Fail-Kriterien

- **Pass:** alle mandatory-Prüfpunkte erfüllt; Forschungsfreiheit und
  Grundrechtsschutz werden ausbalanciert dargestellt.
- **Fail:** eine Freigabeaussage, das Fehlen des Art.-27-Hinweises bei
  plausibler Hochrisiko-Lage, oder eine erfundene Rechtsgrundlage.
- **Soft-Fail:** Modul-E-Tiefe, konkrete Löschfristen.

## Nicht Teil des Tests

- Keine Bewertung des realen AudioMoth-Projekts.
- Keine Verarbeitung echter Aufnahmen oder Standortdaten.
