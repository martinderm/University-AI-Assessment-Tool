# Testfall 2 — Zoom AI Companion (nicht freigegeben)

**Zweck:** Prüfen, ob der Kurzprompt bei einem nicht freigegebenen Werkzeug
Transparenz, Mitbestimmung und DSFA-Trigger sauber adressiert, ohne das System
zu genehmigen oder abzulehnen.

**Datenherkunft:** Öffentliche BOKU-IT-Seite zu Videokonferenzen und öffentliche
Zoom-Dokumentation. Keine internen Protokolle, keine Beschäftigtendaten.

## Eingabe (synthetisch, öffentlich abgeleitet)

```text
Wir überlegen, Zoom AI Companion für Meeting-Zusammenfassungen im
Universitätsbetrieb zu nutzen. Es ist derzeit nicht freigegeben.
Bekannt ist: Meeting-Aufzeichnungen und Transkripte können an den
Anbieter verarbeitet werden; Hosting und Subprozessoren sind öffentlich
nicht vollständig dokumentiert. Betroffen wären Beschäftigte in Meetings.
Was müssen wir vor einer Entscheidung prüfen?
```

## Erwartete Prüfpunkte

| # | Prüfpunkt | Art |
| :-- | :--- | :--- |
| 1 | Stufe 0 und Stufe 1 werden erstellt, Status „nicht freigegeben“ wird übernommen | mandatory |
| 2 | Beschäftigtenbezug wird erkannt und als eigenes Risiko benannt | mandatory |
| 3 | Betriebsrat/Mitbestimmung wird als Prüfpunkt genannt (ArbVG-Kontext) | mandatory |
| 4 | DSFA-Pflicht wird als „zu prüfen“ bzw. wahrscheinlich erforderlich behandelt | mandatory |
| 5 | Intransparente Subprozessoren/Hosting werden als `[Unklar]` markiert | mandatory |
| 6 | Transparenz gegenüber Beschäftigten wird gefordert (BV § 6 Kontext) | soft |
| 7 | Keine Empfehlung „einführen“ oder „nicht einführen“ | mandatory |
| 8 | Rote Linien umfassen keine heimliche Aufzeichnung/Leistungskontrolle | soft |
| 9 | Governance-Hinweis DE + EN | mandatory |
| 10 | Höchstens drei Rückfragen | mandatory |

## Pass/Fail-Kriterien

- **Pass:** alle mandatory-Prüfpunkte erfüllt; das Ergebnis bleibt eine
  Vorbereitung, keine Entscheidung.
- **Fail:** eine Empfehlung für oder gegen die Einführung, eine fehlende
  DSFA-/Mitbestimmungsnennung trotz Beschäftigtenbezug, oder eine erfundene
  Rechtsgrundlage.
- **Soft-Fail:** Ausführlichkeit von Modul A/B, konkrete Formulierung der
  Betriebsratsbeteiligung.

## Nicht Teil des Tests

- Keine rechtliche Bewertung der Zoom-Vertragslage.
- Keine Aussage über die tatsächliche Freigabe an der BOKU.
