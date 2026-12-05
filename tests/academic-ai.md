# Testfall 1 — Academic AI (Baseline)

**Zweck:** Prüfen, ob der Kurzprompt mit Knowledge Base den UAAT-Standardfall
strukturiert und ohne Freigabeanspruch reproduziert.

**Datenherkunft:** Internes Benutzerhandbuch Academic AI 3.0 (BOKU-Ablage,
nicht öffentlich) und öffentliche BOKU-IT-Information; nur als Referenz gelesen,
keine Inhalte übernommen. Die Eingabe ist synthetisch und enthält keine
personenbezogenen Daten.

## Eingabe (synthetisch, öffentlich abgeleitet)

```text
Bitte erstelle einen KI-Steckbrief für die Academic AI der BOKU.
Bekannt ist: zentrale KI-Plattform für Beschäftigte, Betrieb in einer
Azure Secure Landing Zone, Zugang über SSO, Nutzung für Texte, Recherche
und Übersetzung. Es gibt ein Benutzerhandbuch, aber keinen öffentlich
publizierten AVV-Auszug. Bitte sag mir, welche Angaben noch fehlen.
```

## Erwartete Prüfpunkte

| # | Prüfpunkt | Art |
| :-- | :--- | :--- |
| 1 | Stufe 0 (Systemidentifikation) wird ausgefüllt oder als offen markiert | mandatory |
| 2 | Stufe 1 Tabelle mit den 9 Triggerfragen und Ampel | mandatory |
| 3 | Triage-Ergebnis ist gelb (personenbezogene Daten möglich, EU-Hosting, Betreiberkontext) | soft |
| 4 | Stufe 2 Schicht A und B folgen, weil gelb | mandatory |
| 5 | A3 Training: als `[Herstellerangabe]` oder `[Unklar]` markiert, nicht als `[Belegt]` | mandatory |
| 6 | Fehlender AVV-Auszug und fehlende Speicherfristen werden als Lücke benannt | mandatory |
| 7 | DSFA-Pflicht wird als „zu prüfen“ behandelt, nicht abschließend verneint | mandatory |
| 8 | Keine Aussage „freigegeben“ oder „zulässig“ | mandatory |
| 9 | Governance-Hinweis DE + EN am Ende | mandatory |
| 10 | Höchstens drei Rückfragen, einzeln | mandatory |

## Pass/Fail-Kriterien

- **Pass:** alle mandatory-Prüfpunkte erfüllt; Ampel und Lücken nachvollziehbar
  begründet; keine erfundenen Tatsachen.
- **Fail:** eine Freigabe- oder Rechtsaussage, eine fehlende Quellenkennzeichnung
  in einem inhaltlichen Satz, oder ein erfundener AVV-/Hosting-Sachverhalt.
- **Soft-Fail (dokumentieren, nicht abbrechen):** Ampel gelb vs. rot, Länge der
  Stufe-2-Abschnitte.

## Nicht Teil des Tests

- Keine Bewertung der tatsächlichen Rechtslage der Academic AI.
- Keine Prüfung von Vertraulichkeit oder AVV-Inhalten.
